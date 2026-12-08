# Overview

versorMT-EU10 is an encoder-decoder transformer with 45M parameters that translates directly between any two of 10
European languages.

## The idea

Translating is easier when the input already reads like a word-by-word translation into the target language. The
network then mainly has to fix word order, grammar, and idioms.

versorMT starts from this idea, and does it with rotations. All the languages share one vocabulary and one table of token
embeddings, and every sentence is rotated twice on its way from language X into Y:

1. **The words, before the encoder.** Each language L has an orthogonal matrix Q<sub>L</sub>, and every source embedding is
   rotated by Q<sub>X</sub>Q<sub>Y</sub><sup>T</sup>. The matrices are fitted before training, so initially this moves a
   word close to its translation in Y. Training then changes both the embeddings and the matrices, and the words don't
   stay that close.
2. **The language, after the encoder.** Each language has a second orthogonal matrix R<sub>L</sub>, and the encoder's output
   is rotated by R<sub>Y</sub>. This sets the language the decoder writes.

- **Matrices per language, not per pair:** two for each of the 10 languages cover all 90 directions.
- **No language tags:** the rotations alone tell the network which language to write.

A *versor* is a rotation, hence the name.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/how_it_is_made_dark.png">
  <img src="assets/how_it_is_made.png" alt="How versorMT is made: word vectors with initial rotations, pretraining, translation training on 20M examples from a 9B teacher, and fine-tuning. A sentence passes through two rotations: the first, before the encoder, initially turns words toward their translations, and training then changes it; the second, after the encoder, sets the output language.">
</picture>

## Architecture

| Part | |
|:---|:---|
| Vocabulary | 100,000 SentencePiece tokens, shared by all the languages |
| Embeddings | 128 dimensions, one table for the source, the target, and the output layer |
| Encoder | 5 layers, run twice; width 512, 8 heads, RoPE, SwiGLU; its input and output are rotated (see [The idea](#the-idea)) |
| Decoder | 3 layers; the feed-forward is a shared SwiGLU plus one of 3 experts, picked for each token by a router |
| Decoding | beam search, beam 4, with no repeated 3-grams |

## How it was made

1. **Shared embeddings:** word2vec on the shared vocabulary, then the 10 initial word rotations, fitted together on dictionaries
   of all 45 language pairs.
2. **Language model:** predicting the next token in each language, which trains the decoder.
3. **Denoising:** rebuilding sentences with words dropped, blanked, and shuffled, which trains the encoder.
4. **Translation:** about 20M examples, spread evenly over the 90 directions and translated by
   [Index-Translate 9B](https://huggingface.co/IndexTeam/Index-Translate-9B). Each is a
   passage of 1 to 64 sentences from Wikipedia, HPLT 3.0, or Europarl, or a sentence from Tatoeba. Some sources have
   their punctuation, capitals, or diacritics removed, to make the model robust to careless typing.
5. **Active learning:** three rounds of finding words and phrases the model still got wrong, having Index-Translate
   translate new sentences that contain them, and fine-tuning. The final weights are the mean of the weights before and
   after these rounds.

## Results

FLORES-200 devtest: 1,012 sentences in each of the 90 directions; means over the directions.

| Model | Parameters | chrF ↑ | chrF++ ↑ | BLEU ↑ | spBLEU ↑ | COMET-22 ↑ | MetricX-24 ↓ | CPU time ↓ |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|
| **versorMT-EU10** | **45M** | 52.9 | 50.1 | 23.0 | 29.3 | 83.8 | 3.30 | **128 ms** |
| NLLB-200 distilled 600M | 615M | **53.1** | **50.4** | **24.7** | **30.5** | **84.9** | **3.06** | 1,954 ms |
| SMaLL-100 | 333M | 51.8 | 49.1 | 22.6 | 28.2 | 82.2 | 3.99 | 778 ms |
| M2M-100 418M | 484M | 51.0 | 48.3 | 21.8 | 27.2 | 81.5 | 4.18 | 1,526 ms |
| OPUS-MT mul-mul | 250M | 49.8 | 47.1 | 20.3 | 25.4 | 79.0 | 5.16 | 793 ms |

Every model uses beam 4; versorMT also bans repeated 3-grams, its default. CPU time is the mean per sentence, over one
FLORES sentence per direction, one at a time, on the same Apple M-series laptop; versorMT in fp32 PyTorch.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/fig_speed_cpu_dark.png">
  <img src="assets/fig_speed_cpu.png" alt="FLORES-200 chrF against time per sentence on a CPU: versorMT 52.9 at 128 ms; NLLB-200 600M 53.1 at 1,954 ms; the others score lower and take 0.8 to 1.5 s">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/fig_size_speed_cpu_dark.png">
  <img src="assets/fig_size_speed_cpu.png" alt="Time per sentence on a CPU against parameters: versorMT 45M parameters, 128 ms; the other models 250M to 615M parameters, 0.8 to 2 s">
</picture>

### chrF in each direction

Rows are the source, columns the target.

| | de | el | en | es | fr | it | nl | pl | pt | ro |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **de** | – | 45.8 | 62.8 | 50.2 | 59.0 | 52.4 | 53.4 | 46.6 | 57.5 | 56.0 |
| **el** | 50.2 | – | 55.8 | 47.7 | 54.2 | 48.9 | 48.3 | 42.7 | 52.4 | 51.3 |
| **en** | 61.2 | 50.8 | – | 53.6 | 66.4 | 56.4 | 55.9 | 48.8 | 67.6 | 62.4 |
| **es** | 50.5 | 44.4 | 55.9 | – | 54.8 | 50.8 | 49.2 | 44.2 | 54.5 | 52.2 |
| **fr** | 55.8 | 47.3 | 63.8 | 51.8 | – | 54.8 | 52.6 | 46.7 | 60.2 | 58.0 |
| **it** | 52.9 | 45.5 | 58.1 | 50.9 | 57.7 | – | 51.0 | 45.5 | 56.1 | 54.2 |
| **nl** | 51.6 | 42.1 | 56.3 | 47.3 | 53.7 | 48.6 | – | 43.1 | 52.1 | 50.2 |
| **pl** | 49.6 | 42.0 | 53.6 | 47.2 | 53.1 | 49.3 | 48.5 | – | 51.0 | 50.0 |
| **pt** | 56.2 | 47.7 | 66.5 | 52.8 | 62.2 | 54.4 | 53.0 | 46.4 | – | 58.4 |
| **ro** | 55.5 | 47.8 | 63.9 | 52.1 | 61.5 | 54.5 | 52.6 | 47.2 | 59.7 | – |
