# Kgalagadi Camera-Trap Audit

Taxonomy: TB-Science domain `Science`, field `Ecology`; repository track `science-ecology` (camera-trap biodiversity monitoring). Task type: `REPRODUCE`.

Camera-trap data-reduction and diversity-estimation brief. The agent receives a real, published camera-trap image corpus with its sequence annotations and must rebuild station effort, independent detections under the standard thirty minute rule, pooled relative abundance, and a bias-corrected incidence-based Chao2 richness estimate with sampling completeness. No model is trained and no network is used.

## Source

Snapshot Safari, Snapshot Kgalagadi, version 1.0 (2019). Labeled Information Library of Alexandria: Biology and Conservation, https://lila.science/datasets/snapshot-kgalagadi . Licence CDLA-Permissive-1.0.

The corpus ships in `environment/data/reference/kga/` and is copied into `tests/reference/kga/` for the separate verifier. It contains eight stations (A03, A07, A10, A11, B01, B03, B07, B08) with every frame that has a public photograph, the original sequence identifiers, capture times and taxon labels, and a licence notice.

## Difficulty

The photographs are real and the annotations are the dataset's own sequence-level labels, so the work is the reduction that camera-trap ecologists actually do. Frames must be collapsed into sequences before anything is counted, and the thirty minute rule has to be applied to the sequence start times per station and species; counting frames, or counting sequences without the gap rule, changes every abundance figure. Effort comes from the capture span of each station rather than from the nominal deployment length, and the pooled relative abundance divides by the sum over stations. The richness estimate then depends on incidence rather than abundance, so species recorded at one or two stations drive the Chao2 correction, and the completeness follows from it. A single off by one in the gap rule or the span moves graded values past tolerance.

## Reference solution

`solution/solve.py` reads `annotations.csv`, groups frames by station and sequence, sets each sequence's time to its earliest frame, splits each station and species run where the gap exceeds thirty minutes, computes station spans from the earliest and latest capture times, pools detections over the summed span for relative abundance, and computes the bias-corrected Chao2 estimate from station incidence. `solution/solve.sh` stages the corpus and smoke-runs the analysis.

## Verification

`tests/conftest.py` stages the corpus under `/app/data/reference/kga`, runs the submitted `/app/solve.py` as an unprivileged user, and loads the four output tables. `tests/test_outputs.py` checks headers, composite row keys, integer counts, and decimals within `0.002`. `tests/expected.json` holds the reference values. `tests/test.sh` emits CTRF and writes the reward to `/logs/verifier/reward.txt`. Reward is 1 only when every check passes.
