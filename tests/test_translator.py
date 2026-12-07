import logging
from pathlib import Path

import pytest
import torch

from helpers import CONFIG, SENTENCES, write_release
from versormt import Translator
from versormt import translator as module
from versormt.network import Network


def test_a_text_gives_a_string_and_a_list_gives_a_list(translator: Translator) -> None:
    one = translator.translate(SENTENCES[0], src="en", tgt="pl")
    assert isinstance(one, str) and one
    assert translator.translate([SENTENCES[0]], src="en", tgt="pl") == [one]
    assert translator.translate([], src="en", tgt="pl") == []


def test_batching_changes_neither_the_translations_nor_their_order(translator: Translator) -> None:
    alone = [translator.translate(s, src="en", tgt="pl") for s in SENTENCES]
    assert len(set(alone)) > 1
    for batch_size in (2, 32):
        assert translator.translate(SENTENCES, src="en", tgt="pl", batch_size=batch_size) == alone


def test_the_languages_change_the_translation(translator: Translator) -> None:
    to_polish, to_german = (translator.translate(SENTENCES[1], src="en", tgt=t) for t in ("pl", "de"))
    assert to_polish != to_german


def test_empty_texts_stay_empty(translator: Translator) -> None:
    out = translator.translate(["", SENTENCES[0], "  "], src="en", tgt="pl")
    assert out == ["", translator.translate(SENTENCES[0], src="en", tgt="pl"), ""]


def test_bad_languages_are_refused(translator: Translator) -> None:
    assert translator.languages == CONFIG["languages"]
    with pytest.raises(ValueError, match="unknown language 'xx'"):
        translator.translate("a cat", src="en", tgt="xx")
    with pytest.raises(ValueError, match="both 'en'"):
        translator.translate("a cat", src="en", tgt="en")


def test_a_long_text_is_cut_with_a_warning(translator: Translator, caplog: pytest.LogCaptureFixture) -> None:
    with caplog.at_level(logging.WARNING):
        translator.translate(" ".join(SENTENCES), src="en", tgt="pl")
    assert f"cut at {CONFIG['max_length']}" in caplog.text


def test_a_local_folder_loads(tmp_path: Path, translator: Translator, network: Network, tokenizer_model: bytes) -> None:
    loaded = Translator.from_pretrained(write_release(tmp_path / "release", network, tokenizer_model), device="cpu")
    assert loaded.device == torch.device("cpu")
    assert loaded.translate(SENTENCES, src="en", tgt="de") == translator.translate(SENTENCES, src="en", tgt="de")


@pytest.mark.parametrize("name, repository", [
    ("versorMT-EU10", "software-mansion/versorMT-EU10"),
    ("someone/else", "someone/else"),
])
def test_a_name_without_an_owner_is_software_mansions(name, repository, tmp_path: Path, network: Network,
                                                      tokenizer_model: bytes, monkeypatch: pytest.MonkeyPatch) -> None:
    folder, asked = write_release(tmp_path / "release", network, tokenizer_model), []

    def download(repository, *, revision, token, allow_patterns):
        asked.append((repository, revision))
        return str(folder)

    monkeypatch.setattr(module, "snapshot_download", download)
    Translator.from_pretrained(name, revision="v1", device="cpu")
    assert asked == [(repository, "v1")]
