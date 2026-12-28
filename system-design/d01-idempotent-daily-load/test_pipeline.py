import duckdb
import pytest
from pipeline import load_day

DAY = "2026-12-26"
ROWS = [(1, DAY, 10), (2, DAY, 15)]


def total(con):
    return con.execute("SELECT COUNT(*), SUM(amount) FROM fact_sales").fetchone()


def test_running_twice_changes_nothing():
    con = duckdb.connect()
    load_day(con, DAY, ROWS)
    first = total(con)
    load_day(con, DAY, ROWS)
    assert total(con) == first == (2, 25)


def test_rerun_removes_rows_deleted_at_the_source():
    con = duckdb.connect()
    load_day(con, DAY, ROWS)
    load_day(con, DAY, ROWS[:1])
    assert total(con) == (1, 10)


def test_other_days_are_untouched():
    con = duckdb.connect()
    load_day(con, "2026-12-25", [(9, "2026-12-25", 99)])
    load_day(con, DAY, ROWS)
    assert total(con) == (3, 124)


def test_failed_load_keeps_the_old_data():
    con = duckdb.connect()
    load_day(con, DAY, ROWS)
    with pytest.raises(duckdb.Error):
        load_day(con, DAY, [(1, DAY, 10), (2, DAY, "not a number")])
    assert total(con) == (2, 25)
