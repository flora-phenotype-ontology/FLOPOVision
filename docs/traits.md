# Traits and values

FLOPOVision 0.1 returns a probability for every value of 26 traits. The values are basic categories to which the more
specific classes of the Flora Phenotype Ontology (FLOPO) and PATO are mapped; for example every FLOPO colour class is mapped
to one of ten basic colours through the FLOPO colour hierarchy. A value needed at least 50 training species to be included.

"Species" is the number of training species for which the floras allow the value; a species can allow several values.
"Balanced accuracy" is measured on genera held out from training (see [evaluation.md](evaluation.md)).

## `branching`

5,950 training species; balanced accuracy on held-out genera 0.73 (1,244 species tested).

| Value | Species |
|---|---|
| branched | 4,362 |
| unbranched | 1,983 |

## `corolla_shape`

3,755 training species; balanced accuracy on held-out genera 0.49 (583 species tested).

| Value | Species |
|---|---|
| bell | 1,176 |
| funnel | 1,120 |
| tubular | 1,066 |
| rotate | 337 |
| salverform | 274 |
| urn | 274 |
| two-lipped | 98 |

## `flower_colour`

19,969 training species; balanced accuracy on held-out genera 0.65 (3,675 species tested).

| Value | Species |
|---|---|
| white | 8,124 |
| yellow | 7,498 |
| purple | 3,944 |
| pink | 3,160 |
| green | 2,436 |
| red | 2,285 |
| blue | 1,381 |
| orange | 686 |
| brown | 636 |
| black | 70 |

## `flower_position`

7,163 training species; balanced accuracy on held-out genera 0.78 (1,415 species tested).

| Value | Species |
|---|---|
| terminal | 4,134 |
| axillary | 3,701 |

## `fruit_colour`

8,113 training species; balanced accuracy on held-out genera 0.32 (1,344 species tested).

| Value | Species |
|---|---|
| brown | 3,496 |
| red | 1,581 |
| green | 1,136 |
| yellow | 1,082 |
| black | 1,023 |
| orange | 636 |
| purple | 600 |
| white | 540 |
| blue | 218 |
| pink | 121 |

## `fruit_shape`

16,097 training species; balanced accuracy on held-out genera 0.48 (3,011 species tested).

| Value | Species |
|---|---|
| elongate | 7,684 |
| ovoid | 6,623 |
| globose | 4,775 |
| flattened | 826 |

## `fruit_type`

11,029 training species; balanced accuracy on held-out genera 0.73 (2,468 species tested).

| Value | Species |
|---|---|
| capsule | 3,799 |
| achene | 2,811 |
| legume | 1,261 |
| berry | 1,080 |
| drupe | 821 |
| nut | 764 |
| follicle | 339 |
| utricle | 183 |
| caryopsis | 95 |
| silique | 79 |
| schizocarp | 58 |

## `habit`

19,441 training species; balanced accuracy on held-out genera 0.89 (4,790 species tested).

| Value | Species |
|---|---|
| herb | 9,889 |
| shrub | 7,089 |
| tree | 5,319 |
| climber | 1,135 |

## `inflorescence`

13,369 training species; balanced accuracy on held-out genera 0.59 (2,676 species tested).

| Value | Species |
|---|---|
| raceme | 4,616 |
| panicle | 2,867 |
| cyme | 2,858 |
| spike | 1,768 |
| umbel | 1,097 |
| corymb | 934 |
| capitulum | 612 |

## `leaf_apex`

16,721 training species; balanced accuracy on held-out genera 0.52 (2,120 species tested).

| Value | Species |
|---|---|
| acute | 8,202 |
| obtuse | 7,358 |
| acuminate | 6,307 |
| mucronate | 1,209 |
| emarginate | 461 |

## `leaf_arrangement`

4,720 training species; balanced accuracy on held-out genera 0.64 (879 species tested).

| Value | Species |
|---|---|
| alternate | 2,643 |
| opposite | 2,073 |
| whorled | 230 |

## `leaf_attachment`

4,732 training species; balanced accuracy on held-out genera 0.79 (945 species tested).

| Value | Species |
|---|---|
| sessile | 2,924 |
| petiolate | 2,260 |

## `leaf_base`

12,721 training species; balanced accuracy on held-out genera 0.52 (1,905 species tested).

| Value | Species |
|---|---|
| cuneate | 8,174 |
| rounded | 3,491 |
| cordate | 2,058 |
| truncate | 1,309 |
| decurrent | 849 |
| clasping | 744 |

## `leaf_complexity`

7,385 training species; balanced accuracy on held-out genera 0.88 (2,660 species tested).

| Value | Species |
|---|---|
| compound | 6,450 |
| simple | 1,088 |

## `leaf_hair`

16,352 training species; balanced accuracy on held-out genera 0.83 (3,785 species tested).

| Value | Species |
|---|---|
| hairy | 10,512 |
| glabrous | 9,045 |

## `leaf_margin`

9,861 training species; balanced accuracy on held-out genera 0.68 (2,561 species tested).

| Value | Species |
|---|---|
| toothed | 5,150 |
| entire | 4,851 |
| lobed | 907 |

## `leaf_persistence`

2,651 training species; balanced accuracy on held-out genera 0.87 (601 species tested).

| Value | Species |
|---|---|
| deciduous | 1,385 |
| evergreen | 1,306 |

## `leaf_position`

2,234 training species; balanced accuracy on held-out genera 0.81 (516 species tested).

| Value | Species |
|---|---|
| basal | 1,689 |
| cauline | 884 |

## `leaf_shape`

20,482 training species; balanced accuracy on held-out genera 0.53 (1,791 species tested).

| Value | Species |
|---|---|
| lanceolate | 8,277 |
| ovate | 7,417 |
| elliptic | 6,863 |
| oblong | 5,495 |
| linear | 3,640 |
| obovate | 2,793 |
| cordate | 2,626 |
| round | 1,406 |

## `leaf_texture`

9,788 training species; balanced accuracy on held-out genera 0.63 (1,571 species tested).

| Value | Species |
|---|---|
| coriaceous | 4,635 |
| papery | 2,903 |
| membranous | 2,731 |
| fleshy | 981 |

## `life_span`

11,932 training species; balanced accuracy on held-out genera 0.80 (3,559 species tested).

| Value | Species |
|---|---|
| perennial | 8,875 |
| annual | 3,458 |
| biennial | 590 |

## `posture`

12,410 training species; balanced accuracy on held-out genera 0.71 (3,033 species tested).

| Value | Species |
|---|---|
| erect | 9,082 |
| ascending | 2,660 |
| prostrate | 1,949 |
| climbing | 1,185 |

## `spines`

2,082 training species; balanced accuracy on held-out genera 0.78 (756 species tested).

| Value | Species |
|---|---|
| present | 1,756 |
| absent | 326 |

## `stem_hair`

10,178 training species; balanced accuracy on held-out genera 0.84 (2,432 species tested).

| Value | Species |
|---|---|
| hairy | 6,777 |
| glabrous | 4,372 |

## `stem_shape`

3,677 training species; balanced accuracy on held-out genera 0.67 (445 species tested).

| Value | Species |
|---|---|
| terete | 2,286 |
| angular | 1,015 |
| quadrangular | 602 |

## `substrate`

1,073 training species; balanced accuracy on held-out genera 0.94 (162 species tested).

| Value | Species |
|---|---|
| epiphytic | 672 |
| terrestrial | 472 |
