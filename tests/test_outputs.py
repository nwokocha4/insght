"""Graded checks for the Snapshot Kgalagadi camera-trap audit.

The submitted /app/solve.py is run once as an unprivileged user against the
staged image corpus and annotations. Each output table is checked against the
values the reference analysis produces: exact keys and strings, with a 2e-3
tolerance on decimals.
"""
import csv
import json
import os

import pytest

from conftest import OUTPUT_DIR, run_solution

TOL = 2e-3
TABLES = {
    "station_effort": ["station", "trap_days", "images"],
    "independent_detections": ["station", "species", "detections"],
    "relative_abundance": ["species", "detections", "trap_days", "rai"],
    "richness_estimate": ["metric", "value"],
}
NUMERIC = {
    "station_effort": {"trap_days", "images"},
    "independent_detections": {"detections"},
    "relative_abundance": {"detections", "trap_days", "rai"},
    "richness_estimate": {"value"},
}
KEYS = {
    "station_effort": ["station"],
    "independent_detections": ["station", "species"],
    "relative_abundance": ["species"],
    "richness_estimate": ["metric"],
}


@pytest.fixture(scope="session")
def expected():
    with open(os.path.join(os.path.dirname(__file__), "expected.json"), encoding="utf-8") as f:
        return json.load(f)


@pytest.fixture(scope="session")
def outputs():
    run_solution()
    loaded = {}
    for name in TABLES:
        path = os.path.join(OUTPUT_DIR, "%s.csv" % name)
        assert os.path.exists(path), "missing output %s" % path
        with open(path, newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            assert reader.fieldnames == TABLES[name], "%s header mismatch: %r" % (
                name, reader.fieldnames)
            loaded[name] = list(reader)
    return loaded


def row_key(row, columns):
    return tuple(row.get(col, "") for col in columns)


def check_rows(name, got, want):
    columns = KEYS[name]
    numeric = NUMERIC[name]
    exp = {row_key(row, columns): row for row in want}
    seen = set()
    for row in got:
        k = row_key(row, columns)
        assert k in exp, "%s has unknown key %r" % (name, (k,))
        assert k not in seen, "%s has duplicate key %r" % (name, (k,))
        seen.add(k)
        for col, expected_value in exp[k].items():
            actual = row.get(col, "")
            if col in numeric:
                try:
                    ok = abs(float(actual) - float(expected_value)) <= TOL
                except (TypeError, ValueError):
                    ok = False
                assert ok, "%s %s %s: got %r want %s" % (
                    name, (k,), col, actual, expected_value)
            else:
                assert actual == expected_value, "%s %s %s: got %r want %r" % (
                    name, (k,), col, actual, expected_value)
    assert seen == set(exp), "%s missing keys %r" % (
        name, sorted(set(exp) - seen))


def test_station_effort(outputs, expected):
    check_rows("station_effort", outputs["station_effort"], expected["station_effort"])


def test_independent_detections(outputs, expected):
    check_rows(
        "independent_detections",
        outputs["independent_detections"],
        expected["independent_detections"],
    )


def test_relative_abundance(outputs, expected):
    check_rows("relative_abundance", outputs["relative_abundance"], expected["relative_abundance"])


def test_richness_estimate(outputs, expected):
    check_rows("richness_estimate", outputs["richness_estimate"], expected["richness_estimate"])
