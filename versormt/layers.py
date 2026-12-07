"""Transformer building blocks: rotary positions, attention, SwiGLU, the decoder's mixture of experts, and the
post-norm layer they make up."""

import torch
import torch.nn as nn
import torch.nn.functional as F

_ROPE = {}  # (device, head dim) -> (cos, sin) for positions 0.., grown on demand


def rope(t: torch.Tensor, start: int = 0) -> torch.Tensor:
    """Rotary position embedding of t [rows, heads, length, head dim] for positions start.. (base 10000; the first
    half of each head's dimensions is rotated against the second half)."""
    n, dh = t.shape[2], t.shape[3]
    table = _ROPE.get((t.device, dh))
    if table is None or table[0].shape[0] < start + n:
        freq = 1.0 / 10000 ** (torch.arange(0, dh, 2, device=t.device, dtype=torch.float32) / dh)
        ang = torch.arange(max(start + n, 512), device=t.device, dtype=torch.float32)[:, None] * freq
        table = _ROPE[t.device, dh] = (ang.cos(), ang.sin())
    cos, sin = table[0][start : start + n], table[1][start : start + n]
    a, b = t.float().chunk(2, dim=-1)
    return torch.cat([a * cos - b * sin, a * sin + b * cos], dim=-1).to(t.dtype)


class Attention(nn.Module):
    """Multi-head attention with q, k and v stacked in one input projection (in_proj). Self-attention (qkv) rotates
    queries and keys with RoPE. Cross-attention (q, kv) has no positions, and each head's query is scaled down to
    norm qcap when it is longer."""

    def __init__(self, d: int, heads: int, qcap: float = 0.0):
        super().__init__()
        self.in_proj = nn.Linear(d, 3 * d)
        self.out_proj = nn.Linear(d, d)
        self.heads, self.qcap = heads, qcap

    def _split(self, t):  # [rows, length, d] -> [rows, heads, length, d / heads]
        return t.view(t.shape[0], t.shape[1], self.heads, -1).transpose(1, 2)

    def qkv(self, x, start: int = 0):
        q, k, v = map(self._split, self.in_proj(x).chunk(3, dim=-1))
        return rope(q, start), rope(k, start), v

    def q(self, x):
        d = x.shape[-1]
        q = self._split(F.linear(x, self.in_proj.weight[:d], self.in_proj.bias[:d]))
        return q * (self.qcap / q.float().norm(dim=-1, keepdim=True).clamp_min(1e-6)).clamp(max=1).to(q.dtype)

    def kv(self, mem, w):
        """Keys and values of the encoder output mem, with the key/value weight w ([2d, d], see Network.prepare)."""
        d = mem.shape[-1]
        k, v = map(self._split, F.linear(mem, w, self.in_proj.bias[d:]).chunk(2, dim=-1))
        return k, v

    def attend(self, q, k, v, mask=None):
        """mask: True where a query may attend."""
        o = F.scaled_dot_product_attention(q, k, v, attn_mask=mask)
        return self.out_proj(o.transpose(1, 2).reshape(q.shape[0], q.shape[2], -1))


class SwiGLU(nn.Module):
    """w2(silu(a) * b) with [a, b] = w13 x, no biases."""

    def __init__(self, d: int, hidden: int):
        super().__init__()
        self.w13 = nn.Linear(d, 2 * hidden, bias=False)
        self.w2 = nn.Linear(hidden, d, bias=False)

    def forward(self, x):
        a, b = self.w13(x).chunk(2, dim=-1)
        return self.w2(F.silu(a) * b)


class MoE(nn.Module):
    """A shared SwiGLU plus one expert SwiGLU per token, chosen by argmax of the router; the expert's output is added
    with weight 1."""

    def __init__(self, d: int, shared: int, expert: int, experts: int):
        super().__init__()
        self.shared = SwiGLU(d, shared)
        self.experts = nn.ModuleList(SwiGLU(d, expert) for _ in range(experts))
        self.router = nn.Linear(d, experts, bias=False)

    def forward(self, x):
        pick = self.router(x).argmax(-1, keepdim=True)
        out = self.shared(x)
        if x.device.type == "cpu":
            # Each token through its own expert only: ~6% faster on CPU, same result as the masked loop below. It
            # has data-dependent shapes; a runtime that cannot run them can drop this branch.
            flat, idx_of = x.reshape(-1, x.shape[-1]), pick.reshape(-1)
            add = torch.zeros_like(out).reshape(-1, out.shape[-1])
            for e, ff in enumerate(self.experts):
                idx = (idx_of == e).nonzero(as_tuple=True)[0]
                if len(idx):
                    add[idx] = ff(flat[idx])
            return out + add.view_as(out)
        # Every expert on every token, the choice as a mask: fixed shapes, and no GPU -> CPU sync (GPUs, export).
        for e, ff in enumerate(self.experts):
            out = out + (pick == e).to(x.dtype) * ff(x)
        return out


class Block(nn.Module):
    """A post-norm layer: x = LayerNorm(x + sublayer(x)) for self-attention, cross-attention (decoder only) and ff."""

    def __init__(self, d: int, heads: int, ff: nn.Module, cross_qcap: float | None = None):
        super().__init__()
        self.self_attn, self.norm_sa = Attention(d, heads), nn.LayerNorm(d)
        if cross_qcap is not None:
            self.cross_attn, self.norm_ca = Attention(d, heads, qcap=cross_qcap), nn.LayerNorm(d)
        self.ff, self.norm_ff = ff, nn.LayerNorm(d)

    def forward(self, x, mask):
        """Encoder layer over whole sentences (mask: the keys that are not padding)."""
        x = self.norm_sa(x + self.self_attn.attend(*self.self_attn.qkv(x), mask))
        return self.norm_ff(x + self.ff(x))

    def step(self, x, c: dict, mem_mask, start: int):
        """Decoder layer for the newest token x [rows, 1, d] at position start. c is this layer's cache: self-attention
        keys and values of the earlier tokens ("k", "v", extended here) and cross-attention keys and values of the
        encoder output ("mk", "mv")."""
        q, k, v = self.self_attn.qkv(x, start)
        c["k"], c["v"] = torch.cat([c["k"], k], 2), torch.cat([c["v"], v], 2)
        x = self.norm_sa(x + self.self_attn.attend(q, c["k"], c["v"]))
        x = self.norm_ca(x + self.cross_attn.attend(self.cross_attn.q(x), c["mk"], c["mv"], mem_mask))
        return self.norm_ff(x + self.ff(x))
