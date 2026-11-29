# Dataset provenance

The corpus is a contiguous station subset of Snapshot Kgalagadi, a Snapshot Safari camera-trap programme published through LILA BC.

Dataset page: https://lila.science/datasets/snapshot-kgalagadi

Citation: Snapshot Safari, Snapshot Kgalagadi, version 1.0 (2019). Labeled Information Library of Alexandria: Biology and Conservation. https://lila.science/datasets/snapshot-kgalagadi

The published image records and sequence-level annotations were taken from `SnapshotKgalagadi_S1_v1.0.json.zip` and the photographs from the public image folder `snapshot-safari/KGA/KGA_public/`. Eight stations were retained: A03, A07, A10, A11, B01, B03, B07, B08. Every frame with a public image at those stations is included, with the original file names and the original station, sequence identifier, capture time, and taxon label. Frames whose photograph is absent from the public image folder were dropped from the corpus and from the annotations together.

Processing applied for packaging: images were resized so the width does not exceed 640 pixels, re-encoded as JPEG at quality 82, and collected into `images.tar`, which the task image extracts to `images/`. Annotations were exported to `annotations.csv` without relabelling; where a photograph carries no published annotation, its sequence label is written as `empty`.

Licence: CDLA-Permissive-1.0, see `LICENCE.txt`.
