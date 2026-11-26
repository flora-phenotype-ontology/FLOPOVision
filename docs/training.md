# How the model was trained

FLOPOVision was trained without any hand-labelled photograph. The labels come from published floras, the photographs from
iNaturalist, and the two are joined by the species name.

## 1. Trait values from floras

A language model reads the morphological description of a taxon in a flora and writes each statement as an annotation with
the Flora Phenotype Ontology (FLOPO): the plant part (Plant Ontology), the quality (PATO or FLOPO) and, where given, the
number, size or frequency. The annotations follow fixed patterns and are checked against the ontology. The extraction code,
the patterns and the ontology are in <https://github.com/flora-phenotype-ontology/flopoontology>.

## 2. Labels for species

For each species and trait the label is the set of values that any flora allows (`labels.py` in `flopo2/traitvision/` of the
ontology repository). The rules:

- a value is allowed when a flora states it, alone or as a member of "X or Y";
- a value said to occur "rarely" or "sometimes" is not a positive;
- a trait that no flora mentions is unknown; there is never a negative label from silence;
- specific classes are mapped to basic values through the ontology hierarchy (for example every colour class to one of ten
  basic colours), and a compound leaf is inferred from any statement about a leaflet.

## 3. Photographs

Research-grade observations from iNaturalist Open Data for the labelled species, with a limit of photographs per species
and per observer: about 1.56 million photographs of 33,281 species. Each photograph is embedded once with the image tower of
BioCLIP 2 (ViT-L/14, output L2-normalised, 768 numbers). The encoder is not changed.

## 4. Heads

One head per trait: `Linear(768, 1024)`, `GELU`, `Dropout(0.2)`, `Linear(1024, values)`, softmax.

A species is one training example. Up to 64 of its photographs are passed through the head, the probabilities are averaged
over the photographs, and the loss is the negative log of the probability that falls on the values the floras allow:

    loss = -log( sum over allowed values v of  mean over photographs p of  P(v | p) )

This fits the kind of label that floras give. A flora states what the species can look like, often with several values, and
a single photograph shows one plant and only some of its organs. The loss asks that the photographs of the species together
agree with the allowed values, and leaves the head free on any single photograph.

Optimiser AdamW (learning rate 0.001 with a one-cycle schedule, weight decay 0.05), batches of 512 species, 40 epochs. All 26
heads train in about 20 minutes on one GPU from the stored embeddings.

## Reproducing the released heads

`training/train_release.py DIR OUT` expects in `DIR`:

- `emb/emb-*.npy` with matching `emb-*.ids`: the image embeddings and the iNaturalist photo ids, one per line;
- `labels-v5.tsv`: columns `taxon`, `trait`, `allowed` (values separated by `|`);
- `inat-photos-v3-all.tsv`: columns `photo_id`, `taxon`.

These files are produced by the pipeline in `flopo2/traitvision/` of the ontology repository (`extract.py`, `labels.py`,
`inat_select.py`, `download.py`, `embed.py`). The script writes `flopovision-heads.safetensors` and `config.json`.
