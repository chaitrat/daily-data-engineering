"""Runs every SQL lesson: setup.sql + solution.sql must produce expected.csv."""

import csv
from pathlib import Path

import duckdb
import pytest

LESSONS = sorted(p.parent for p in Path(__file__).parents[1].glob("sql/*/solution.sql"))


@pytest.mark.parametrize("lesson", LESSONS, ids=lambda p: p.name)
def test_lesson(lesson):
    con = duckdb.connect()
    con.execute((lesson / "setup.sql").read_text())
    result = con.execute((lesson / "solution.sql").read_text())
    columns = [c[0] for c in result.description]
    actual = [["" if v is None else str(v) for v in row] for row in result.fetchall()]
    with open(lesson / "expected.csv", newline="") as f:
        header, *expected = list(csv.reader(f))
    assert columns == header
    assert actual == expected
