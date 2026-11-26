"""Traits for a folder of photographs, one row per photograph and trait value with a probability of 0.05 or more.

    python examples/batch.py PHOTO_FOLDER > traits.tsv
"""
import sys
from pathlib import Path

from flopovision import FLOPOVision

model = FLOPOVision()
paths = sorted(p for p in Path(sys.argv[1]).iterdir() if p.suffix.lower() in ('.jpg', '.jpeg', '.png'))
print('photograph\ttrait\tvalue\tprobability')
for start in range(0, len(paths), 32):
    chunk = paths[start:start + 32]
    for path, pred in zip(chunk, model.predict(chunk, per_photo=True)):
        for trait, p in pred.items():
            for value, prob in sorted(p.items(), key=lambda kv: -kv[1]):
                if prob >= 0.05:
                    print(f'{path.name}\t{trait}\t{value}\t{prob:.3f}')
