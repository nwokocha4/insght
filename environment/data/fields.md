# Input field description

The task has one input, the folder `reference/kga`:

- `images/<station>/` holds the camera-trap photographs for each of the eight stations. File names follow the corpus naming, so frames of one sequence sort together within a station.
- `annotations.csv` has one row per photograph with these fields: `image` (path relative to `images`), `station`, `sequence` (the sequence identifier shared by the frames of one burst), `datetime` (`YYYY-MM-DD HH:MM:SS`), and `category` (the taxon assigned to that sequence, including `empty` and `human`).
- `LICENCE.txt` and `SOURCE.md` record the corpus licence and its provenance.

The corpus is a contiguous subset of Snapshot Kgalagadi, so every photograph listed in `annotations.csv` is present on disk and no other photographs are present.
