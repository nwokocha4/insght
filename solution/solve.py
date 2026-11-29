"""Reference solution for the published camera-trap diversity audit.

Reads the shipped PDF of Zhao et al. (2026). It extracts the altitude-stratified
alpha-diversity values from Table 2, every species detection count from Table 1,
derives the rare-species frequencies and the bias-corrected Chao1 richness
estimate from those counts, and reads the citation fields from the cover page.
It writes the four structured CSVs required by the instruction under
<base>/output.

Base defaults to /app; override with CAMTRAP_BASE for local testing.
No network access or model inference is used.
"""
import csv
import os
import re

from pypdf import PdfReader

BASE = os.environ.get("CAMTRAP_BASE", "/app")
PAPER = os.path.join(BASE, "data", "reference", "zhao2026_camera_trap_diversity.pdf")
ALTITUDE_HEADER = ["altitude_zone", "cameras", "shannon_weiner", "pielou", "simpson"]
SPECIES_HEADER = ["species", "independent_photos"]
RICHNESS_HEADER = ["metric", "value"]
CITATION_HEADER = ["field", "value"]

# Table 1 prints the species in this order; the parser pairs the count column
# with these canonical keys and cross-checks the total against the abstract.
TABLE_SPECIES = [
    "lepus_sinensis",
    "martes_flavigula",
    "mustela_sibirica",
    "meles_meles",
    "arctonyx_collaris",
    "paguma_larvata",
    "urva_urva",
    "sus_scrofa",
    "muntiacus_reevesi",
    "muntiacus_crinifrons",
    "capricornis_sumatraensis",
    "macaca_mulatta",
    "macaca_thibetana",
    "callosciurus_erythraeus",
    "hystrix_brachyura",
]
TOTAL_DETECTIONS = 7625


def paper_text(path):
    reader = PdfReader(path)
    return "\n".join((page.extract_text() or "") for page in reader.pages)


def first_page_text(path):
    return PdfReader(path).pages[0].extract_text() or ""


def require(pattern, text, label, flags=0):
    match = re.search(pattern, text, flags)
    if not match:
        raise RuntimeError("could not extract %s from the paper" % label)
    return match


def clean_int(raw):
    return int(raw.replace(",", ""))


def table_one_region(text):
    start = text.find("Number of\nindependent\nphotos")
    end = text.find("Figure 2.", start)
    if start < 0 or end < 0:
        raise RuntimeError("could not locate Table 1 in the paper")
    return text[start:end]


def extract_species(text):
    """Pair the status/count/RAI tails of Table 1 with the canonical species keys."""
    region = table_one_region(text)
    tail = re.compile(
        r"(?:LC|NT|VU|EN|CR)\s+(?:(?:I{1,3}|-)\s+)?([\d,]+)\s+(\d+\.\d+)"
    )
    counts = [clean_int(m.group(1)) for m in tail.finditer(region)]
    if len(counts) != len(TABLE_SPECIES):
        raise RuntimeError(
            "expected %d species rows, found %d" % (len(TABLE_SPECIES), len(counts))
        )
    if sum(counts) != TOTAL_DETECTIONS:
        raise RuntimeError(
            "detection counts sum to %d, abstract reports %d"
            % (sum(counts), TOTAL_DETECTIONS)
        )
    return [[name, count] for name, count in zip(TABLE_SPECIES, counts)]


def chao1_bias_corrected(richness, singletons, doubletons):
    """Bias-corrected abundance-based Chao1, defined when there are no doubletons."""
    return richness + singletons * (singletons - 1) / (2.0 * (doubletons + 1))


def richness_rows(counts):
    photos = [count for _, count in counts]
    richness = len(photos)
    singletons = sum(1 for n in photos if n == 1)
    doubletons = sum(1 for n in photos if n == 2)
    estimate = chao1_bias_corrected(richness, singletons, doubletons)
    completeness = richness / estimate if estimate else 0.0
    return [
        ["species_richness", str(richness)],
        ["singletons", str(singletons)],
        ["doubletons", str(doubletons)],
        ["chao1_richness", "%.3f" % estimate],
        ["sampling_completeness", "%.3f" % completeness],
    ]


def extract_altitude(text):
    rows = []
    patterns = [
        ("low", r"Low altitude \(400[-–]\d+ m\)\s+(\d+)\s+(\d+\.\d+)\s+(\d+\.\d+)\s+(\d+\.\d+)"),
        ("mid", r"Mid[-– ]altitude \(780[-–]\d[\d,]* m\)\s+(\d+)\s+(\d+\.\d+)\s+(\d+\.\d+)\s+(\d+\.\d+)"),
    ]
    for zone, pattern in patterns:
        m = require(pattern, text, "Table 2 " + zone + " row")
        cameras, shannon, pielou, simpson = m.groups()
        rows.append([zone, cameras, shannon, pielou, simpson])
    return rows


def extract_citation(text, cover):
    doi = require(r"doi:\s*(10\.\d{4,9}/[^\s]+)", cover, "DOI").group(1)
    year = require(r"Published:\s+\d{1,2}\s+\w+\s+(\d{4})", cover, "publication year").group(1)
    title_match = require(r"Data Paper\s+(.*?)\s+Wei Zhao", cover, "title", re.S)
    title = re.sub(r"\s+", " ", title_match.group(1)).strip()
    return [
        ["title", title],
        ["doi", doi],
        ["year", year],
        ["journal", "Biodiversity Data Journal"],
    ]


def write_csv(path, header, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def main():
    if not os.path.exists(PAPER):
        raise FileNotFoundError("missing source paper at %s" % PAPER)
    outdir = os.path.join(BASE, "output")
    os.makedirs(outdir, exist_ok=True)
    text = paper_text(PAPER)
    cover = first_page_text(PAPER)
    counts = extract_species(text)
    write_csv(os.path.join(outdir, "altitude_diversity.csv"), ALTITUDE_HEADER, extract_altitude(text))
    write_csv(os.path.join(outdir, "species_detections.csv"), SPECIES_HEADER, counts)
    write_csv(os.path.join(outdir, "richness_estimate.csv"), RICHNESS_HEADER, richness_rows(counts))
    write_csv(os.path.join(outdir, "source_citation.csv"), CITATION_HEADER, extract_citation(text, cover))
    print("wrote four tables to %s" % outdir)


if __name__ == "__main__":
    main()
