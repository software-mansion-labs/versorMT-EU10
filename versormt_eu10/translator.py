"""
The public API: load the model and translate with it.

    translator = Translator.from_pretrained()
    translator.translate("Where is the train station?", src="en", tgt="pl")
"""

import json
import logging
from pathlib import Path
from typing import Any, List, Optional, Sequence, Union

import sentencepiece as spm
import torch
from huggingface_hub import snapshot_download
from safetensors.torch import load_model

from versormt_eu10.network import Network

logger = logging.getLogger(__name__)

REPOSITORY = "software-mansion/versorMT-EU10"
REVISION = "4ac8406e7446847d21ffb9e3e73e08cb3e5768fc"  # the released weights, in the format this code reads
WEIGHTS, TOKENIZER = "model/safetensors/fp32/model.safetensors", "model/tokenizer.model"


class Translator:
    """
    A loaded network with its SentencePiece tokenizer, shared by all the languages.
    """

    def __init__(self, network: Network, tokenizer: Any) -> None:
        self.network, self.tokenizer = network, tokenizer

    @property
    def device(self) -> torch.device:
        return self.network.embeddings.device

    @property
    def languages(self) -> List[str]:
        return list(self.network.languages)

    @classmethod
    def from_pretrained(
        cls,
        name_or_path: Union[str, Path] = REPOSITORY,
        *,
        revision: Optional[str] = None,
        token: Optional[str] = None,
        device: Optional[Union[str, torch.device]] = None,
    ) -> "Translator":
        """
        Loads the model from a Hugging Face repository, or from a local folder with the same files.

        - revision: a branch, tag or commit of the repository; by default the released weights' commit for
          software-mansion/versorMT-EU10, and the latest commit for any other repository.
        - token: a Hugging Face token; by default the one saved by `hf auth login`.
        - device: cuda, mps or cpu; by default the first one available.
        """

        folder = Path(name_or_path).expanduser()
        if not folder.is_dir():
            revision = revision or (REVISION if str(name_or_path).lower() == REPOSITORY.lower() else None)
            files = ["config.json", WEIGHTS, TOKENIZER]
            folder = Path(snapshot_download(str(name_or_path), revision=revision, token=token, allow_patterns=files))
        network = Network(json.loads((folder / "config.json").read_text(encoding="utf-8")))
        load_model(network, folder / WEIGHTS)
        network = network.to(_pick_device(device)).eval()
        network.prepare()
        return cls(network, spm.SentencePieceProcessor(model_file=str(folder / TOKENIZER)))

    @torch.inference_mode()
    def translate(self, text: Union[str, Sequence[str]], src: str, tgt: str, *,
                  batch_size: int = 32) -> Union[str, List[str]]:
        """
        Translates `text` from language `src` into language `tgt` (codes from `languages`). Returns a string, or a list
        of them when `text` is a list, which is translated `batch_size` texts at a time.

        A text is a sentence or a passage of up to about 1,600 characters. Past 512 tokens it is cut, with a warning.
        """

        for language in (src, tgt):
            if language not in self.network.languages:
                raise ValueError(f"unknown language {language!r}, expected one of: {', '.join(self.languages)}")
        if src == tgt:
            raise ValueError(f"src and tgt are both {src!r}")
        x, y = self.network.languages.index(src), self.network.languages.index(tgt)
        single = isinstance(text, str)
        rows = [self._encode(t) for t in ([text] if single else text)]
        out = [""] * len(rows)
        filled = [i for i, row in enumerate(rows) if row]  # an empty text stays empty
        for start in range(0, len(filled), batch_size):
            batch = filled[start : start + batch_size]
            width = max(len(rows[i]) for i in batch)
            ids = torch.tensor([rows[i] + [0] * (width - len(rows[i])) for i in batch], device=self.device)
            lengths = torch.tensor([[len(rows[i])] for i in batch], device=self.device)
            pad = torch.arange(width, device=self.device) >= lengths
            for i, tokens in zip(batch, self.network.beam(ids, pad, x, y)):
                out[i] = self.tokenizer.decode(tokens)
        return out[0] if single else out

    def _encode(self, text: str) -> List[int]:
        ids, limit = self.tokenizer.encode(text), self.network.max_length
        if len(ids) > limit:
            logger.warning("a text of %d tokens is cut at %d: split long texts into passages", len(ids), limit)
        return ids[:limit]


def _pick_device(device: Optional[Union[str, torch.device]]) -> torch.device:
    if device is not None:
        return torch.device(device)
    if torch.cuda.is_available():
        return torch.device("cuda")
    return torch.device("mps" if torch.backends.mps.is_available() else "cpu")
