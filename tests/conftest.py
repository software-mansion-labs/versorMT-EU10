import pytest
import sentencepiece as spm

from helpers import random_network, small_tokenizer
from versormt_eu10 import Translator
from versormt_eu10.network import Network


@pytest.fixture
def network() -> Network:
    return random_network()


@pytest.fixture(scope="session")
def tokenizer_model() -> bytes:
    return small_tokenizer()


@pytest.fixture
def translator(network: Network, tokenizer_model: bytes) -> Translator:
    return Translator(network, spm.SentencePieceProcessor(model_proto=tokenizer_model))
