<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/header_dark.png">
  <img src="docs/assets/header.png" alt="versorMT-EU10: any of 10 European languages into any other. 45M parameters; 90 directions, all direct; 52.9 chrF on FLORES-200; 128 ms a sentence on a laptop CPU.">
</picture>

# versorMT-EU10

<p align="center">
  <a href="https://huggingface.co/software-mansion/versorMT-EU10"><img src="https://img.shields.io/badge/%F0%9F%A4%97-weights-bb3418?style=for-the-badge" alt="Weights on Hugging Face"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/code-Apache%202.0-bb3418?style=for-the-badge" alt="Code license: Apache 2.0"></a>
  <a href="https://ai.swmansion.com/license/v1.0"><img src="https://img.shields.io/badge/weights-Software%20Mansion%20AI%20License-bb3418?style=for-the-badge" alt="Weights license: Software Mansion AI License"></a>
  <a href="https://discord.swmansion.com"><img src="https://img.shields.io/badge/Discord-join%20us-bb3418?style=for-the-badge&logo=discord&logoColor=white" alt="Join the Software Mansion Discord"></a>
</p>

**versorMT-EU10** is a small **machine translation** model: one network that translates between any two of 10 European
languages, without going through English. It runs with the `versormt` Python package.

- **10 languages, 90 directions:** German, Greek, English, Spanish, French, Italian, Dutch, Polish, Portuguese, and
  Romanian.
- **45M parameters**, a 179 MB download in fp32.
- **52.9 chrF** on FLORES-200, next to 53.1 for NLLB-200 600M, a model 14 times its size.
- **128 ms a sentence** on a laptop CPU, 15 times faster than NLLB-200 600M.
- **Sentences or whole passages**, up to 512 tokens at once.

## Install

```bash
pip install versormt
```

Python 3.10 or later. The weights download from [Hugging Face](https://huggingface.co/software-mansion/versorMT-EU10) on
first use. If it refuses the download, log in with `hf auth login`.

## Quick start

```python
from versormt import Translator

translator = Translator.from_pretrained("versorMT-EU10")
translator.translate("Where is the train station?", src="en", tgt="pl")
# 'Gdzie jest stacja kolejowa?'
```

A list of texts is translated in batches:

```python
translator.translate(["Good morning!", "The library closes at eight."], src="en", tgt="fr")
# ['Bonjour !', 'La bibliothèque ferme à huit heures.']
```

`Translator.from_pretrained` picks CUDA, Apple's MPS, or the CPU, in that order.

## Documentation

- [Overview](docs/overview.md): what the model is, how it was made, and how it scores.
- [Usage](docs/usage.md): languages, batches, long texts, and devices.
- [Reference](docs/reference.md): the files, the weights' layout, and notes for porting the model to another runtime.

## Benchmarks

[FLORES-200](https://github.com/facebookresearch/flores) devtest, means over all 90 directions, against other single
models that cover them all. CPU time is per sentence, one at a time, on an Apple M-series laptop.

| Model | Parameters | chrF ↑ | COMET-22 ↑ | CPU time ↓ |
|:---|---:|---:|---:|---:|
| **versorMT-EU10** | **45M** | 52.9 | 83.8 | **128 ms** |
| [NLLB-200 distilled 600M](https://huggingface.co/facebook/nllb-200-distilled-600M) | 615M | **53.1** | **84.9** | 1,954 ms |
| [SMaLL-100](https://huggingface.co/alirezamsh/small100) | 333M | 51.8 | 82.2 | 778 ms |
| [M2M-100 418M](https://huggingface.co/facebook/m2m100_418M) | 484M | 51.0 | 81.5 | 1,526 ms |
| [OPUS-MT mul-mul](https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-mul-mul) | 250M | 49.8 | 79.0 | 793 ms |

The full tables and the method are in the [overview](docs/overview.md#results).

## License

- Code: [Apache 2.0](LICENSE)
- Model weights: [Software Mansion AI License](https://ai.swmansion.com/license/v1.0)

## Community Discord

[Join the Software Mansion Community Discord](https://discord.swmansion.com) to chat about versorMT or other Software
Mansion libraries.

## versorMT is created by Software Mansion AI Labs

<a href="https://ai.swmansion.com/?utm_source=versormt&utm_medium=readme">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/swm_ai_labs_dark.svg">
    <img src="docs/assets/swm_ai_labs.svg" alt="Software Mansion AI Labs" width="122" height="80" align="left">
  </picture>
</a>

We're an end-to-end AI development lab focused on local and hybrid AI. We build and fine-tune models, deploy them
anywhere and turn them into agents that solve real business problems.
[Hire us](https://ai.swmansion.com/?utm_source=versormt&utm_medium=readme#contact).
