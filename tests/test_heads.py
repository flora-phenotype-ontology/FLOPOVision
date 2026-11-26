"""The heads load and return a distribution per trait (no image encoder needed).

    python -m pytest tests            # downloads the heads (82 MB) from the Hugging Face hub on first run
"""
import json
from pathlib import Path

import torch
from huggingface_hub import snapshot_download
from safetensors.torch import load_file

from flopovision import REPO


def test_heads_match_config():
    folder = Path(snapshot_download(REPO, allow_patterns=['flopovision-heads.safetensors', 'config.json']))
    config = json.loads((folder / 'config.json').read_text())
    state = load_file(str(folder / 'flopovision-heads.safetensors'))
    assert len(config['traits']) == 26
    z = torch.nn.functional.normalize(torch.randn(3, config['embedding_dim']), dim=-1)
    for trait, info in config['traits'].items():
        w0, b0 = state[f'{trait}.0.weight'], state[f'{trait}.0.bias']
        w3, b3 = state[f'{trait}.3.weight'], state[f'{trait}.3.bias']
        assert w3.shape[0] == len(info['classes'])
        p = torch.softmax(torch.nn.functional.gelu(z @ w0.T + b0) @ w3.T + b3, -1)
        assert p.shape == (3, len(info['classes'])) and torch.allclose(p.sum(1), torch.ones(3), atol=1e-5)
