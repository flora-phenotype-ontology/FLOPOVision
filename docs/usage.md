# Usage

## Install

```bash
pip install git+https://github.com/flora-phenotype-ontology/FLOPOVision
```

This installs PyTorch, `open_clip_torch`, `safetensors`, `huggingface_hub` and Pillow. On first use the package downloads
the BioCLIP 2 image encoder (about 1.7 GB) and the FLOPOVision heads (82 MB) from the Hugging Face hub into the hub cache.
A GPU is used when one is available.

## Command line

```bash
flopovision photo.jpg                       # the three most probable values of every trait
flopovision a.jpg b.jpg c.jpg --top 1       # several photographs of ONE plant: probabilities are averaged
flopovision photo.jpg --json > traits.json  # every value with its probability
```

Options: `--top N` values per trait (default 3), `--json`, `--device cuda|cpu`, `--weights DIR` (a local folder with
`flopovision-heads.safetensors` and `config.json`), `--encoder DIR` (a local copy of the BioCLIP 2 repository, for machines
without internet access).

## Python

```python
from flopovision import FLOPOVision

model = FLOPOVision()                                  # downloads on first use
plant = model.predict(['whole.jpg', 'flower.jpg'])     # one plant: {'trait': {'value': probability}}
plant['flower_colour']                                 # {'yellow': 0.84, 'white': 0.09, ...}

photos = model.predict(['a.jpg', 'b.jpg'], per_photo=True)   # a list, one result per photograph
z = model.embed(['a.jpg'])                                   # the BioCLIP 2 embedding (768 numbers, length 1)
```

`examples/batch.py` writes a table for a folder of photographs.

## Reading the output

- Every trait gets a distribution over its values that sums to 1, for every photograph. A head cannot say "not visible":
  for a photograph without fruit, `fruit_type` still returns values, usually with low confidence. Use several photographs
  of the plant that show different organs, and treat low maximum probabilities as "unknown".
- The probabilities are those of a model trained on species-level statements. They are useful for ranking and for
  thresholds chosen on your own data; they are not calibrated frequencies.
- The value names are listed in [traits.md](traits.md).

## Offline use

```bash
hf download imageomics/bioclip-2 --local-dir bioclip2
hf download bio-ontology-research-group/FLOPOVision --local-dir heads
flopovision photo.jpg --weights heads --encoder bioclip2
```
