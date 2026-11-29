"""Reference analysis for the Snapshot Kgalagadi camera-trap audit.

Reads the shipped image corpus and its per-image annotations, then rebuilds the
standard camera-trap accounting: station effort from the capture span, one
independent detection per species per station once a run of sequences is split
on a thirty minute gap, pooled relative abundance per hundred trap days, and a
bias-corrected incidence-based Chao2 estimate of species richness with its
sampling completeness.

Base defaults to /app; override with CAMTRAP_BASE for local testing. No
network access is used.
"""
import csv
import os
from collections import defaultdict
from datetime import datetime

BASE = os.environ.get("CAMTRAP_BASE", "/app")
DATA = os.path.join(BASE, "data", "reference", "kga")
ANNOTATIONS = os.path.join(DATA, "annotations.csv")

EFFORT_HEADER = ["station", "trap_days", "images"]
DETECTIONS_HEADER = ["station", "species", "detections"]
RAI_HEADER = ["species", "detections", "trap_days", "rai"]
RICHNESS_HEADER = ["metric", "value"]

NON_SPECIES = {"empty", "human"}
GAP_SECONDS = 30 * 60


def read_annotations(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def parse_stamp(raw):
    return datetime.strptime(raw.strip(), "%Y-%m-%d %H:%M:%S")


def station_effort(rows):
    by_station = defaultdict(list)
    for row in rows:
        by_station[row["station"]].append(parse_stamp(row["datetime"]))
    effort = {}
    table = []
    for station in sorted(by_station):
        stamps = by_station[station]
        days = (max(stamps) - min(stamps)).total_seconds() / 86400.0
        effort[station] = days
        table.append([station, "%.3f" % days, str(len(stamps))])
    return effort, table


def sequence_records(rows):
    """Collapse frames into sequences: one record per station, sequence and taxon."""
    seqs = {}
    for row in rows:
        key = (row["station"], row["sequence"])
        stamp = parse_stamp(row["datetime"])
        entry = seqs.setdefault(key, {"station": row["station"], "stamp": stamp, "taxa": set()})
        if stamp < entry["stamp"]:
            entry["stamp"] = stamp
        label = row["category"].strip()
        if label and label not in NON_SPECIES:
            entry["taxa"].add(label)
    return list(seqs.values())


def independent_detections(sequences):
    """Split each station and species run where the gap exceeds thirty minutes."""
    runs = defaultdict(list)
    for seq in sequences:
        for taxon in seq["taxa"]:
            runs[(seq["station"], taxon)].append(seq["stamp"])
    counts = {}
    for (station, taxon), stamps in runs.items():
        events = 0
        previous = None
        for stamp in sorted(stamps):
            if previous is None or (stamp - previous).total_seconds() > GAP_SECONDS:
                events += 1
            previous = stamp
        counts[(station, taxon)] = events
    return counts


def chao2_bias_corrected(richness, singletons, doubletons):
    return richness + singletons * (singletons - 1) / (2.0 * (doubletons + 1))


def richness_rows(incidence):
    richness = len(incidence)
    singletons = sum(1 for n in incidence.values() if n == 1)
    doubletons = sum(1 for n in incidence.values() if n == 2)
    estimate = chao2_bias_corrected(richness, singletons, doubletons)
    completeness = richness / estimate if estimate else 0.0
    return [
        ["observed_richness", str(richness)],
        ["singletons", str(singletons)],
        ["doubletons", str(doubletons)],
        ["chao2_richness", "%.3f" % estimate],
        ["completeness", "%.3f" % completeness],
    ]


def write_csv(path, header, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def main():
    if not os.path.exists(ANNOTATIONS):
        raise FileNotFoundError("missing annotations at %s" % ANNOTATIONS)
    rows = read_annotations(ANNOTATIONS)
    effort, effort_table = station_effort(rows)
    counts = independent_detections(sequence_records(rows))

    detection_table = [
        [station, taxon, str(counts[(station, taxon)])]
        for station, taxon in sorted(counts)
    ]

    total_days = sum(effort.values())
    by_species = defaultdict(int)
    for (station, taxon), n in counts.items():
        by_species[taxon] += n
    rai_table = [
        [taxon, str(n), "%.3f" % total_days, "%.3f" % (n / total_days * 100.0)]
        for taxon, n in sorted(by_species.items())
    ]

    incidence = defaultdict(set)
    for (station, taxon) in counts:
        incidence[taxon].add(station)
    incidence_counts = {taxon: len(stations) for taxon, stations in incidence.items()}

    outdir = os.path.join(BASE, "output")
    os.makedirs(outdir, exist_ok=True)
    write_csv(os.path.join(outdir, "station_effort.csv"), EFFORT_HEADER, effort_table)
    write_csv(os.path.join(outdir, "independent_detections.csv"), DETECTIONS_HEADER, detection_table)
    write_csv(os.path.join(outdir, "relative_abundance.csv"), RAI_HEADER, rai_table)
    write_csv(os.path.join(outdir, "richness_estimate.csv"), RICHNESS_HEADER, richness_rows(incidence_counts))
    print("wrote four tables to %s" % outdir)


if __name__ == "__main__":
    main()
