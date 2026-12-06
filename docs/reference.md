# Reference

## This repository

```
versormt_eu10/
  translator.py   Translator: the public API
  network.py      the encoder, the decoder step with its KV cache, and beam search
  layers.py       attention with RoPE, SwiGLU, the mixture of experts, the post-norm layer
tests/            tests on a small random model, no download needed
docs/
```

## The weights

On Hugging Face, [software-mansion/versorMT-EU10](https://huggingface.co/software-mansion/versorMT-EU10):

```
config.json                               sizes, the language order, and the decoding settings
model/tokenizer.model                     the SentencePiece model
model/safetensors/fp32/model.safetensors  the weights, 179 MB
```

## Porting to another runtime

- **Languages are not tokens.** They select matrices, `maps` and `hidden_rotations`, by their position in `languages` in
  `config.json`. `Network.prepare()` precomputes the weights for each target language.
- **The source** is the SentencePiece ids alone, without `<s>` or `</s>`, at most 512 of them.
- **The target** starts with `<s>`, whose input gets the learned `bos` vector added to it. `<unk>` is never
  written.
- **The output layer** is the embedding table, with the rows listed in `head_empty` replaced by `head_extra`.
- **The mixture of experts** has two equivalent paths. On the CPU each token runs through its own expert only, which has
  data-dependent shapes. Elsewhere every expert runs on every token and a mask keeps the right one, so shapes are fixed.
- **Decoding** follows `decoding` in `config.json`: the beam size, the n-gram length that may not repeat, and α in the length
  penalty ((5 + length) / 6)<sup>α</sup>.

`Translator.translate` is the reference output: a faithful fp32 port gives the same translations, up to rare differences
from floating-point rounding.
