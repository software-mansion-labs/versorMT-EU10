# versorMT

The Python package for [versorMT-EU10](https://huggingface.co/software-mansion/versorMT-EU10), a small **machine
translation** model: one network that translates between any two of 10 European languages, without going through English.

## Install

```bash
pip install versormt
```

Python 3.10 or later. The weights download from Hugging Face on first use.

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

`translator.languages` lists the language codes. `from_pretrained` picks CUDA, Apple's MPS, or the CPU, in that order;
choose one with `device="cpu"`.

## License

- Code: Apache 2.0
- Model weights: [Software Mansion AI License](https://ai.swmansion.com/license/v1.0)

versorMT is created by [Software Mansion AI Labs](https://ai.swmansion.com/?utm_source=versormt&utm_medium=pypi).
