# Camera-Trap Diversity Audit

Read the open-access data paper shipped at `/app/data/reference/zhao2026_camera_trap_diversity.pdf` and rebuild four tables from its own reported data. The tabulated values must come from the paper, and the richness estimate must follow from the detection counts it reports, not from a lookup, a model, or a web service.

Write the files under `/app/output`.

`altitude_diversity.csv` carries the header `altitude_zone,cameras,shannon_weiner,pielou,simpson`. From Table 2 write one row for the low-altitude gradient keyed `low` and one for the mid-altitude gradient keyed `mid`, copying the camera count and the three indices exactly as printed to three decimals.

`species_detections.csv` carries the header `species,independent_photos`. Reproduce every species in Table 1 with its number of independent photos. Key each row by the scientific name in lower case, genus and specific epithet joined by an underscore, with author citations and any subspecies epithet dropped, so Macaca thibetana huangshanensis becomes `macaca_thibetana` and Capricornis sumatraensis becomes `capricornis_sumatraensis`. Write counts as plain integers without separators.

`richness_estimate.csv` carries the header `metric,value`. Report `species_richness` as the number of species in Table 1, `singletons` as the number detected exactly once, `doubletons` as the number detected exactly twice, `chao1_richness` as the bias-corrected Chao1 abundance estimate of total species richness computed from those detection frequencies, and `sampling_completeness` as the observed richness divided by that estimate. Write values as plain numbers.

`source_citation.csv` carries the header `field,value` and exactly four rows keyed `title`, `doi`, `year` and `journal`, taken from the first page of the paper.

Do not alter the source PDF. Run `python3 /app/solve.py`; it must create all four files. Numeric comparisons use a tolerance of 0.0001 and every key and citation string must match the paper. Missing, duplicate, or extra rows fail the run.

You have 28800 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
