# Evaluation

All numbers on this page come from the training procedure of the released heads, run in five folds in which whole genera are
held out. Every tested species belongs to a genus that the heads did not see, with photographs or with labels. The released
heads themselves are trained on all species, so they have no held-out set of their own.

## Test set and score

A flora can be wrong or incomplete, so the test uses only species for which two independent floras state the same single
value of a trait. A species is predicted from up to 64 photographs: the probabilities are averaged and the most probable value
is compared with the agreed value. The score is balanced accuracy, the mean of the per-value accuracies, so that a frequent
value (most plants are herbs) does not dominate.

## Results by trait

Mean over the 26 traits: 0.696.

| Trait | Values | Training species | Balanced accuracy | Species tested |
|---|---|---|---|---|
| `branching` | 2 | 5,950 | 0.73 | 1,244 |
| `corolla_shape` | 7 | 3,755 | 0.49 | 583 |
| `flower_colour` | 10 | 19,969 | 0.65 | 3,675 |
| `flower_position` | 2 | 7,163 | 0.78 | 1,415 |
| `fruit_colour` | 10 | 8,113 | 0.32 | 1,344 |
| `fruit_shape` | 4 | 16,097 | 0.48 | 3,011 |
| `fruit_type` | 11 | 11,029 | 0.73 | 2,468 |
| `habit` | 4 | 19,441 | 0.89 | 4,790 |
| `inflorescence` | 7 | 13,369 | 0.59 | 2,676 |
| `leaf_apex` | 5 | 16,721 | 0.52 | 2,120 |
| `leaf_arrangement` | 3 | 4,720 | 0.64 | 879 |
| `leaf_attachment` | 2 | 4,732 | 0.79 | 945 |
| `leaf_base` | 6 | 12,721 | 0.52 | 1,905 |
| `leaf_complexity` | 2 | 7,385 | 0.88 | 2,660 |
| `leaf_hair` | 2 | 16,352 | 0.83 | 3,785 |
| `leaf_margin` | 3 | 9,861 | 0.68 | 2,561 |
| `leaf_persistence` | 2 | 2,651 | 0.87 | 601 |
| `leaf_position` | 2 | 2,234 | 0.81 | 516 |
| `leaf_shape` | 8 | 20,482 | 0.53 | 1,791 |
| `leaf_texture` | 4 | 9,788 | 0.63 | 1,571 |
| `life_span` | 3 | 11,932 | 0.80 | 3,559 |
| `posture` | 4 | 12,410 | 0.71 | 3,033 |
| `spines` | 2 | 2,082 | 0.78 | 756 |
| `stem_hair` | 2 | 10,178 | 0.84 | 2,432 |
| `stem_shape` | 3 | 3,677 | 0.67 | 445 |
| `substrate` | 2 | 1,073 | 0.94 | 162 |

The traits with the highest scores describe the whole plant or are visible in most photographs (substrate, leaf complexity,
habit, leaf persistence). The lowest scores are for organs that are absent from most photographs (fruit colour) and for
fine distinctions of shape (leaf apex, corolla shape, leaf shape).

## Other image encoders

BioCLIP 2 was trained with taxonomic names, so part of what the heads use could be knowledge of the taxon. The same heads on
encoders trained without taxonomic names give a mean balanced accuracy of 0.652 (DINOv2) and
0.655 (SigLIP 2), against 0.696 for BioCLIP 2, on the same held-out genera.

## Single plants within a species

The labels are statements about species, so the tests above measure whether the heads recover the value of a species. One
test measures whether a head reads the individual plant. The scarlet and the blue pimpernel (*Lysimachia arvensis* and
*L. loeflingii*) differ in flower colour. With the genus held out from training, the flower colour head separates blue from
red or orange flowers in 5,999 iNaturalist observations with 98.6% agreement with the identification (area under the curve
0.994), and the predicted share of blue flowers follows the published cline: it falls from 55% south of 38 degrees north to
4% between 43 and 48 degrees north in the native range.

For the other traits this kind of test has not been done. See [limitations.md](limitations.md).
