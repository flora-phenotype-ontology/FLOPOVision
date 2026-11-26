# Limits

**Species-level labels.** The heads learn what plants with a stated value look like. For flower colour a head reads the
individual plant (see [evaluation.md](evaluation.md)). For most other traits it is untested whether a prediction that
deviates from the species describes the plant or the photograph.

**The surroundings of the plant.** Predictions shift slightly with the scene. Within a species, traits that cannot vary
between individuals (annual or perennial, growing on soil or on other plants) shift with climate and land cover by about
the same small amount as traits that can. Differences of a few percentage points between groups of photographs of one
species should be treated as an effect of the photographs. Large differences, such as a colour form that makes up half of
the photographs in one region and none in another, are far above this effect.

**No "not visible".** Every head returns a distribution for every photograph. Organ-specific traits (fruit type, fruit
colour, corolla shape) are only meaningful when the organ is in view.

**Coverage.** iNaturalist photographs are concentrated in North America and Europe, and the floras cover the regions of the
world unevenly. Values with fewer than 50 training species are left out. Trees are mostly photographed as leaves and bark,
herbs as flowers.

**Low-accuracy traits.** Fruit colour, leaf apex, corolla shape, leaf shape and fruit shape score between 0.32 and 0.53 in
balanced accuracy on held-out genera. They are included for completeness and should not be used alone.

**The encoder knows taxa.** BioCLIP 2 was trained with taxonomic names. The evaluation holds out genera, which measures
transfer to unseen genera of known families. Transfer to plant groups far from the training data is not measured.

**Sizes.** Version 0.1 has no heads for sizes (plant height, leaf length and others).
