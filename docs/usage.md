# Usage

## Translate a text

```python
from versormt import Translator

translator = Translator.from_pretrained("versorMT-EU10")
translator.translate("Where is the train station?", src="en", tgt="pl")
```

`src` is the text's language and `tgt` the language to translate into. The model doesn't detect the source language.

## Languages

| Code | Language | Code | Language |
|:---|:---|:---|:---|
| `de` | German | `it` | Italian |
| `el` | Greek | `nl` | Dutch |
| `en` | English | `pl` | Polish |
| `es` | Spanish | `pt` | Portuguese |
| `fr` | French | `ro` | Romanian |

`translator.languages` lists the codes. Any two of them make a direction.

## Many texts at once

A list of texts returns a list of translations, in the same order:

```python
translator.translate(["First line.", "Second line."], src="en", tgt="de")
translator.translate(lines, src="en", tgt="de", batch_size=64)  # 32 by default
```

Texts in a batch are padded to the longest one, so batches of similar lengths run faster.

## Long texts

Give the model a sentence, or a passage of up to about 1,600 characters: it was trained on both. A text over 512 tokens
is cut there, with a warning in the log, so split longer documents into paragraphs first.

The model doesn't keep line breaks. To keep them, translate line by line:

```python
"\n".join(translator.translate(text.split("\n"), src="en", tgt="de"))
```

## Weights and hardware

```python
translator = Translator.from_pretrained("versorMT-EU10", device="cpu")
translator = Translator.from_pretrained("owner/name")       # a Hugging Face repository
translator = Translator.from_pretrained("path/to/weights")  # a local folder
```

- **device:** the first available of CUDA, MPS and CPU by default. The model runs in fp32 on all of them.
- **a local folder:** laid out as the [Hugging Face repository](reference.md#the-weights) is.
- **revision:** a branch, tag or commit of the repository; the latest commit by default.
