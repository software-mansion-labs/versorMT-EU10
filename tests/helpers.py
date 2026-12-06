import io
import json
from pathlib import Path

import sentencepiece as spm
import torch
from safetensors.torch import save_model

from versormt_eu10.network import Network

VOCABULARY = 40
CONFIG = {
    "languages": ["de", "en", "pl"], "vocab_size": VOCABULARY, "embedding_dim": 16, "d_model": 32, "heads": 4,
    "encoder_layers": 2, "encoder_loops": 2, "encoder_ff": 48, "decoder_layers": 2,
    "decoder_moe": {"shared": 24, "expert": 24, "experts": 3}, "cross_attention_query_cap": 2.0, "max_length": 24,
    "empty_rows": [1, 2, 7], "decoding": {"beam": 4, "no_repeat_ngram": 3, "length_penalty_alpha": 0.6},
}
SENTENCES = ["the cat sat on the mat", "a dog ran to the red house", "we like green trees and blue water",
             "she sings an old song today", "my brother bought a new bike"]


def random_network() -> Network:
    """
    A small network with random weights; the maps and rotations are orthogonal, as the released ones are.
    """

    torch.manual_seed(0)
    network = Network(CONFIG).eval()
    with torch.no_grad():
        for name in ("embeddings", "bos", "head_bias", "head_extra"):
            torch.nn.init.normal_(getattr(network, name))
        for name in ("maps", "hidden_rotations"):
            parameter = getattr(network, name)
            parameter.copy_(torch.linalg.qr(torch.randn_like(parameter))[0])
        network.head_empty.copy_(torch.tensor(CONFIG["empty_rows"]))
    network.prepare()
    return network


def small_tokenizer() -> bytes:
    model = io.BytesIO()
    spm.SentencePieceTrainer.train(sentence_iterator=iter(SENTENCES * 20), model_writer=model, vocab_size=VOCABULARY,
                                   hard_vocab_limit=True, minloglevel=2)
    return model.getvalue()


def write_release(folder: Path, network: Network, tokenizer: bytes) -> Path:
    (folder / "model/safetensors/fp32").mkdir(parents=True)
    (folder / "config.json").write_text(json.dumps(CONFIG))
    (folder / "model/tokenizer.model").write_bytes(tokenizer)
    save_model(network, str(folder / "model/safetensors/fp32/model.safetensors"))
    return folder
