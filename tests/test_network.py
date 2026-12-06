import torch
import torch.nn.functional as F

from versormt_eu10.layers import MoE, rope
from versormt_eu10.network import BOS, UNK, Network

SOURCE = torch.tensor([[5, 9, 12, 30, 8]])
NO_PAD = torch.zeros_like(SOURCE, dtype=torch.bool)


def test_the_target_rotation_is_folded_into_the_cross_attention(network: Network) -> None:
    y = 2
    memory = network.encode(SOURCE, NO_PAD, 1, y)
    cache = network.start_cache(memory, NO_PAD, y)
    d = memory.shape[-1]
    for layer, c in zip(network.decoder, cache["layers"]):
        projection = layer.cross_attn.in_proj
        k, v = F.linear(memory @ network.hidden_rotations[y], projection.weight[d:], projection.bias[d:]).chunk(2, -1)
        for expected, actual in ((k, c["mk"]), (v, c["mv"])):
            torch.testing.assert_close(actual.transpose(1, 2).flatten(2), expected, atol=1e-5, rtol=1e-4)


def test_padding_does_not_change_the_encoder_output(network: Network) -> None:
    n = SOURCE.shape[1]
    padded = torch.cat([SOURCE, torch.zeros(1, 4, dtype=torch.long)], 1)
    pad = torch.arange(n + 4)[None] >= n
    torch.testing.assert_close(network.encode(padded, pad, 0, 1)[:, :n], network.encode(SOURCE, NO_PAD, 0, 1))


def test_the_cached_decoder_matches_one_pass_over_the_whole_target(network: Network) -> None:
    target = torch.tensor([[BOS, 9, 4, 17, 22]])
    memory = network.encode(SOURCE, NO_PAD, 0, 1)
    cache = network.start_cache(memory, NO_PAD, 1)
    stepped = torch.stack([network.step_logits(target[:, t : t + 1], cache) for t in range(target.shape[1])], 1)

    x = network.src_proj(F.embedding(target, network.embeddings)) + (target == BOS).unsqueeze(-1) * network.bos
    causal = torch.ones(target.shape[1], target.shape[1], dtype=torch.bool).tril()
    for layer, c in zip(network.decoder, cache["layers"]):
        x = layer.norm_sa(x + layer.self_attn.attend(*layer.self_attn.qkv(x), causal))
        x = layer.norm_ca(x + layer.cross_attn.attend(layer.cross_attn.q(x), c["mk"], c["mv"], cache["attend"]))
        x = layer.norm_ff(x + layer.ff(x))
    whole = network.head_proj(x) @ network.out_table.T + network.head_bias
    torch.testing.assert_close(stepped, whole, atol=1e-4, rtol=1e-4)


def test_each_token_goes_to_the_expert_the_router_picks() -> None:
    torch.manual_seed(0)
    moe = MoE(16, 24, 24, 3)
    x = torch.randn(2, 5, 16)
    pick = moe.router(x).argmax(-1)
    assert len(pick.unique()) > 1
    expected = moe.shared(x) + torch.stack([ff(x) for ff in moe.experts])[pick, torch.arange(2)[:, None],
                                                                          torch.arange(5)]
    torch.testing.assert_close(moe(x), expected)


def test_rope_continues_from_its_start_position() -> None:
    t = torch.randn(1, 2, 6, 8)
    torch.testing.assert_close(rope(t)[:, :, 4:], rope(t[:, :, 4:], start=4))


def test_beam_search_repeats_no_trigram_and_never_writes_unk(network: Network) -> None:
    for y in (1, 2):
        out = network.beam(SOURCE, NO_PAD, 0, y)[0]
        trigrams = list(zip(out, out[1:], out[2:]))
        assert len(trigrams) == len(set(trigrams))
        assert UNK not in out and len(out) < network.max_length


def test_a_beam_of_one_is_greedy_search(network: Network) -> None:
    network.decoding = {"beam": 1, "no_repeat_ngram": 100, "length_penalty_alpha": 0.6}
    cache = network.start_cache(network.encode(SOURCE, NO_PAD, 0, 1), NO_PAD, 1)
    tokens = [BOS]
    while len(tokens) < network.max_length:
        logits = network.step_logits(torch.tensor([tokens[-1:]]), cache)
        logits[:, UNK] = float("-inf")
        tokens.append(int(logits.argmax()))
        if tokens[-1] == 2:  # </s>
            tokens.pop()
            break
    assert network.beam(SOURCE, NO_PAD, 0, 1)[0] == tokens[1:]
