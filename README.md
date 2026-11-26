# FLOPOVision

FLOPOVision reads 26 morphological traits of a plant from a photograph: growth habit, life span, leaf shape and margin,
leaf and stem hair, flower colour, corolla shape, inflorescence, fruit type and others. It does not need to know the
species, and it was trained without any hand-labelled photograph.

```bash
pip install git+https://github.com/flora-phenotype-ontology/FLOPOVision
flopovision photo.jpg --top 2
```

```
flower_colour      blue 0.92, pink 0.04
habit              herb 0.98, shrub 0.01
life_span          annual 0.99, perennial 0.01
...
```

```python
from flopovision import FLOPOVision
model = FLOPOVision()
model.predict(['whole.jpg', 'flower.jpg'])   # several photographs of one plant are averaged
```

The trained weights are on the Hugging Face hub:
[bio-ontology-research-group/FLOPOVision](https://huggingface.co/bio-ontology-research-group/FLOPOVision).

## What it is

The model is one small network ("head") per trait on top of the frozen image encoder of
[BioCLIP 2](https://huggingface.co/imageomics/bioclip-2). The trait values come from the
[Flora Phenotype Ontology (FLOPO)](https://github.com/flora-phenotype-ontology/flopoontology).

The training labels are statements from published floras. A language model annotated the flora descriptions with FLOPO,
which gives, for each species, the values that the floras allow for each trait. The photographs are research-grade
iNaturalist observations of those species: about 1.56 million photographs of 33,281 species. A species is one training
example, and the loss asks that its photographs together agree with the values its floras allow. Details:
[docs/training.md](docs/training.md).

## Traits and accuracy

Balanced accuracy on species of genera that were held out from training, for species on whose value two independent floras
agree. Mean over the 26 traits: 0.70. All values and the number of training species for each: [docs/traits.md](docs/traits.md).
How the numbers were measured: [docs/evaluation.md](docs/evaluation.md).

| Trait | Values (most frequent first) | Balanced accuracy |
|---|---|---|
| `branching` | branched, unbranched | 0.73 |
| `corolla_shape` | bell, funnel, tubular, rotate, salverform ... | 0.49 |
| `flower_colour` | white, yellow, purple, pink, green ... | 0.65 |
| `flower_position` | terminal, axillary | 0.78 |
| `fruit_colour` | brown, red, green, yellow, black ... | 0.32 |
| `fruit_shape` | elongate, ovoid, globose, flattened | 0.48 |
| `fruit_type` | capsule, achene, legume, berry, drupe ... | 0.73 |
| `habit` | herb, shrub, tree, climber | 0.89 |
| `inflorescence` | raceme, panicle, cyme, spike, umbel ... | 0.59 |
| `leaf_apex` | acute, obtuse, acuminate, mucronate, emarginate | 0.52 |
| `leaf_arrangement` | alternate, opposite, whorled | 0.64 |
| `leaf_attachment` | sessile, petiolate | 0.79 |
| `leaf_base` | cuneate, rounded, cordate, truncate, decurrent ... | 0.52 |
| `leaf_complexity` | compound, simple | 0.88 |
| `leaf_hair` | hairy, glabrous | 0.83 |
| `leaf_margin` | toothed, entire, lobed | 0.68 |
| `leaf_persistence` | deciduous, evergreen | 0.87 |
| `leaf_position` | basal, cauline | 0.81 |
| `leaf_shape` | lanceolate, ovate, elliptic, oblong, linear ... | 0.53 |
| `leaf_texture` | coriaceous, papery, membranous, fleshy | 0.63 |
| `life_span` | perennial, annual, biennial | 0.80 |
| `posture` | erect, ascending, prostrate, climbing | 0.71 |
| `spines` | present, absent | 0.78 |
| `stem_hair` | hairy, glabrous | 0.84 |
| `stem_shape` | terete, angular, quadrangular | 0.67 |
| `substrate` | epiphytic, terrestrial | 0.94 |

## Documentation

| Page | Content |
|---|---|
| [docs/usage.md](docs/usage.md) | Installation, command line, Python, offline use, how to read the output |
| [docs/traits.md](docs/traits.md) | Every trait and value with the number of training species |
| [docs/evaluation.md](docs/evaluation.md) | Test design, results by trait, other encoders, single plants within a species |
| [docs/training.md](docs/training.md) | Labels from floras, photographs, the loss, how to retrain |
| [docs/limitations.md](docs/limitations.md) | What the predictions should and should not be used for |

## Limits in brief

The labels describe species, so a prediction that deviates from the species is supported for flower colour and untested for
most other traits. Every head returns values for every photograph, including for an organ that is not in view. Small
differences between groups of photographs of one species reflect the photographs. See
[docs/limitations.md](docs/limitations.md).

## Repository

| Path | Content |
|---|---|
| `flopovision/` | The Python package and command line tool |
| `training/train_release.py` | Trains the released heads from stored embeddings and labels |
| `examples/batch.py` | Traits for a folder of photographs as a table |
| `tests/` | Checks that the published heads load and match their configuration |

The code that extracts trait values from floras, selects and embeds the photographs, and runs the evaluations is in
`flopo2/traitvision/` of the [ontology repository](https://github.com/flora-phenotype-ontology/flopoontology).

## Licence

Code and weights: MIT. BioCLIP 2 is MIT-licensed by its authors. No photograph is redistributed; the iNaturalist
photographs used for training carry CC0 and Creative Commons licences of their owners.

A paper describing the method is in preparation.
