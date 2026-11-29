# Kgalagadi Camera-Trap Audit

The folder `/app/data/reference/kga` holds a real camera-trap corpus from Snapshot Kgalagadi, part of Snapshot Safari. The subfolder `images` has one folder per camera station and holds every photograph. The file `annotations.csv` has one row per photograph with the station, the sequence identifier, the capture time, and the taxon assigned to that sequence. The corpus covers eight stations.

Rebuild the standard camera-trap accounting and write four CSV files under `/app/output`.

`station_effort.csv` carries the header `station,trap_days,images` and one row per station, sorted by station. Report `trap_days` as the elapsed time in days between the earliest and latest capture time at that station, without adding a day, to three decimals, and `images` as the number of photographs listed for that station.

`independent_detections.csv` carries the header `station,species,detections` and one row for every station and taxon with at least one detection, sorted by station and species. Collapse photographs into sequences using the sequence identifier, and let a sequence carry the taxon named in its rows. Treat every taxon except `empty` and `human` as one species. A sequence starts a new independent detection when its earliest capture time is more than thirty minutes after the earliest capture time of the previous sequence of the same species at the same station; otherwise it continues the same detection. Report `detections` as an integer.

`relative_abundance.csv` carries the header `species,detections,trap_days,rai` and one row per species, sorted by species. Report `detections` as the total across stations, `trap_days` as the sum over all eight stations, and `rai` as detections per hundred trap days, with both decimals to three places.

`richness_estimate.csv` carries the header `metric,value`. Report `observed_richness` as the number of species in the corpus, `singletons` and `doubletons` as the number of species recorded at exactly one and exactly two stations, `chao2_richness` as the bias-corrected incidence-based Chao2 estimate of total species richness computed from those station incidences, and `completeness` as observed richness divided by that estimate to three decimals.

Do not modify the annotations or the photographs. Run `python3 /app/solve.py`; it must create all four files. Numeric comparisons use a tolerance of 0.002. Missing, duplicate, or extra rows fail the run.

You have 28800 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
