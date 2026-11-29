# Source provenance

The corpus is a station subset of Snapshot Kgalagadi, a Snapshot Safari camera-trap programme published through LILA BC. The photographs, sequence identifiers, capture times, stations, and taxon labels all come from the published dataset; nothing was relabelled or synthesised.

Dataset page: https://lila.science/datasets/snapshot-kgalagadi

Citation: Snapshot Safari, Snapshot Kgalagadi, version 1.0 (2019). Labeled Information Library of Alexandria: Biology and Conservation. https://lila.science/datasets/snapshot-kgalagadi

Licence: Community Data License Agreement - Permissive, Version 1.0 (CDLA-Permissive-1.0), https://cdla.dev/permissive-1-0/ . The licence notice ships with the data in `environment/data/reference/kga/LICENCE.txt`.

Retrieval:

- Metadata: https://storage.googleapis.com/public-datasets-lila/snapshot-safari/KGA/SnapshotKgalagadi_S1_v1.0.json.zip
- Images: public folder `https://storage.googleapis.com/public-datasets-lila/snapshot-safari/KGA/KGA_public/` , one object per photograph.

Subset: the eight stations A03, A07, A10, A11, B01, B03, B07, B08. Every frame at those stations that has a photograph in the public image folder is included; frames without a public photograph were dropped from both the images and the annotations. Images were resized to a maximum width of 640 pixels, re-encoded as JPEG at quality 82, and collected into `images.tar`, which the environment Dockerfile extracts to `images/`. Annotations were exported to `annotations.csv` with the original labels; photographs without a published annotation carry the label of their sequence, `empty`.

Verification performed in authoring: every image listed in `annotations.csv` is present on disk, the image count per station in the shipped corpus equals the count in the published records for that station, and the reference analysis in `solution/solve.py` reproduces `tests/expected.json` exactly.
