"""The network: an encoder-decoder transformer with beam search (KV cache).

Source in language x, translated into language y (x, y: indices in config "languages"):
  e = embeddings[ids] @ W_xy, W_xy = Q_x Q_y^T (Q = maps[x], one orthogonal matrix per language)
  h = encoder(src_proj(e)): encoder_layers layers run encoder_loops times; RoPE in self-attention, no position
      embeddings
  the decoder reads h rotated by R_y (hidden_rotations[y]); prepare() folds R_y into its cross-attention weights
Target: decoder input src_proj(embeddings[token]) (+ bos for <s>); decoder layers with a mixture of experts;
logits = head_proj(h) @ E^T + head_bias, E = embeddings with the rows head_empty replaced by head_extra.
"""

import torch
import torch.nn as nn
import torch.nn.functional as F

from versormt_eu10.layers import Block, MoE, SwiGLU

UNK, BOS, EOS = 0, 1, 2


class Network(nn.Module):
    def __init__(self, cfg: dict):
        super().__init__()
        n, v, e, d, h = len(cfg["languages"]), cfg["vocab_size"], cfg["embedding_dim"], cfg["d_model"], cfg["heads"]
        moe = cfg["decoder_moe"]
        self.languages, self.max_length, self.loops = cfg["languages"], cfg["max_length"], cfg["encoder_loops"]
        self.decoding = cfg["decoding"]
        self.embeddings = nn.Parameter(torch.zeros(v, e))
        self.maps = nn.Parameter(torch.zeros(n, e, e))
        self.src_proj = nn.Linear(e, d)
        self.bos = nn.Parameter(torch.zeros(d))
        self.encoder = nn.ModuleList(Block(d, h, SwiGLU(d, cfg["encoder_ff"])) for _ in range(cfg["encoder_layers"]))
        self.hidden_rotations = nn.Parameter(torch.zeros(n, d, d))
        self.decoder = nn.ModuleList(Block(d, h, MoE(d, moe["shared"], moe["expert"], moe["experts"]),
                                           cross_qcap=cfg["cross_attention_query_cap"])
                                     for _ in range(cfg["decoder_layers"]))
        self.head_proj = nn.Linear(d, e)
        self.head_bias = nn.Parameter(torch.zeros(v))
        self.register_buffer("head_empty", torch.zeros(len(cfg["empty_rows"]), dtype=torch.long))
        self.head_extra = nn.Parameter(torch.zeros(len(cfg["empty_rows"]), e))

    @torch.no_grad()
    def prepare(self):
        """Once, after loading and moving to the device: the output table E, and per target language y every
        cross-attention key/value weight with R_y folded in ((h R_y) W^T = h (W R_y^T)^T)."""
        self.out_table = self.embeddings.index_copy(0, self.head_empty, self.head_extra)
        d = self.src_proj.out_features
        self.kv_w = [[layer.cross_attn.in_proj.weight[d:] @ r.T for layer in self.decoder]
                     for r in self.hidden_rotations]

    def encode(self, src, src_pad, x: int, y: int):
        """Encoder output for token ids src [rows, length] (src_pad: True at padding)."""
        w = (self.maps @ self.maps[y].T)[torch.full((src.shape[0],), x, device=src.device)]  # W_xy per row
        emb = F.embedding(src, self.embeddings).masked_fill(src_pad.unsqueeze(-1), 0.0)
        h = self.src_proj(torch.bmm(emb, w))
        mask = ~src_pad[:, None, None, :]
        for _ in range(self.loops):
            for layer in self.encoder:
                h = layer(h, mask)
        return h

    def start_cache(self, memory, src_pad, y: int) -> dict:
        """Decoding state: per decoder layer the cross-attention keys/values of the encoder output and empty
        self-attention keys/values."""
        layers = []
        for layer, w in zip(self.decoder, self.kv_w[y]):
            k, v = layer.cross_attn.kv(memory, w)
            layers.append({"mk": k, "mv": v, "k": k[:, :, :0], "v": v[:, :, :0]})
        return {"layers": layers, "attend": ~src_pad[:, None, None, :], "len": 0}

    def step_logits(self, tok, cache: dict):
        """Logits [rows, vocabulary] of the token after tok [rows, 1]; extends the cache."""
        x = self.src_proj(F.embedding(tok, self.embeddings)) + (tok == BOS).unsqueeze(-1) * self.bos
        for layer, c in zip(self.decoder, cache["layers"]):
            x = layer.step(x, c, cache["attend"], cache["len"])
        cache["len"] += 1
        return self.head_proj(x[:, -1]) @ self.out_table.T + self.head_bias

    @torch.no_grad()
    def beam(self, src, src_pad, x: int, y: int) -> list[list[int]]:
        """Beam search over a batch, settings from config "decoding": each sentence keeps the k best partial
        translations by total log-probability; the best finished one wins under the length penalty
        ((5 + length) / 6) ** alpha. A token that would repeat an n-gram (n = no_repeat_ngram) of the same
        translation is banned, and <unk> is never written. At most max_length tokens."""
        k, alpha, no_repeat = (self.decoding[key] for key in ("beam", "length_penalty_alpha", "no_repeat_ngram"))
        n, dev = src.shape[0], src.device
        src, src_pad = src[:, : self.max_length], src_pad[:, : self.max_length]
        memory = self.encode(src, src_pad, x, y).repeat_interleave(k, 0)
        src_pad = src_pad.repeat_interleave(k, 0)
        tgt = torch.full((n * k, 1), BOS, device=dev)
        rows = [[BOS] for _ in range(n * k)]  # tgt on the host
        scores = torch.full((n, k), float("-inf"), device=dev)
        scores[:, 0] = 0  # the beams start identical: keep one
        done = torch.zeros(n * k, dtype=torch.bool, device=dev)
        done_host = [False] * (n * k)
        cache = self.start_cache(memory, src_pad, y)
        base = torch.arange(n, device=dev).unsqueeze(1) * k
        identity = list(range(n * k))
        finished = None  # log-probabilities of a finished row: </s> at no cost, nothing else
        for _ in range(self.max_length - 1):
            logp = torch.log_softmax(self.step_logits(tgt[:, -1:], cache).float(), -1)
            logp[:, UNK] = float("-inf")
            if len(rows[0]) >= no_repeat:  # ban t where the last n - 1 tokens occurred before followed by t
                ban_r, ban_t = [], []
                for r, row in enumerate(rows):
                    if done_host[r]:
                        continue
                    p, m = row[len(row) - no_repeat + 1 :], no_repeat - 1
                    for i in range(len(row) - no_repeat + 1):
                        if row[i : i + m] == p:
                            ban_r.append(r)
                            ban_t.append(row[i + m])
                if ban_r:
                    logp[torch.tensor(ban_r, device=dev), torch.tensor(ban_t, device=dev)] = float("-inf")
            if any(done_host):
                if finished is None:
                    finished = torch.full_like(logp[0], float("-inf"))
                    finished[EOS] = 0
                logp = torch.where(done.unsqueeze(1), finished, logp)
            # the k best of each row, then the k best of those k * k (= one top-k over k * vocabulary)
            row_top, row_idx = (scores.reshape(-1, 1) + logp).topk(k, dim=1)
            top, at = row_top.reshape(n, k * k).topk(k, dim=1)
            pick = (base + at // k).reshape(-1)
            tok = row_idx.reshape(n, k * k).gather(1, at).reshape(-1, 1)
            pick_host, tok_host = torch.stack([pick, tok.squeeze(1)]).tolist()
            moved = pick_host != identity
            tgt = torch.cat([tgt[pick] if moved else tgt, tok], dim=1)
            if moved:  # self-attention keys/values follow their rows (cross-attention ones are equal within a beam)
                for c in cache["layers"]:
                    c["k"], c["v"] = c["k"][pick], c["v"][pick]
            rows = [rows[p] + [t] for p, t in zip(pick_host, tok_host)]
            done_host = [done_host[p] or t == EOS for p, t in zip(pick_host, tok_host)]
            done = torch.tensor(done_host, device=dev)
            scores = top
            if all(done_host):
                break
        lengths = torch.tensor([row.index(EOS) if EOS in row else len(row) for row in rows], device=dev)
        best = (scores / ((5 + lengths.reshape(n, k)) / 6) ** alpha).argmax(dim=1)
        out = []
        for i, b in enumerate(best.tolist()):
            row = rows[i * k + b]
            out.append(row[1 : row.index(EOS)] if EOS in row else row[1:])
        return out
