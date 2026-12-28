"""A daily load that is safe to run twice."""

import duckdb

SCHEMA = """
CREATE TABLE IF NOT EXISTS fact_sales (sale_id INTEGER, sale_date DATE, amount DECIMAL(10, 2));
"""


def load_day(con, day, rows):
    """Replace one day's partition with `rows`, as a single transaction."""
    wrong_day = [r for r in rows if r[1] != day]
    if wrong_day:
        raise ValueError(f"{len(wrong_day)} row(s) do not belong to {day}")

    con.execute(SCHEMA)
    con.execute("BEGIN")
    try:
        con.execute("DELETE FROM fact_sales WHERE sale_date = ?", [day])
        if rows:
            con.executemany("INSERT INTO fact_sales VALUES (?, ?, ?)", rows)
        con.execute("COMMIT")
    except Exception:
        con.execute("ROLLBACK")
        raise


if __name__ == "__main__":
    db = duckdb.connect()
    batch = [(1, "2026-12-26", 10), (2, "2026-12-26", 15)]
    for attempt in ("first run", "retry"):
        load_day(db, "2026-12-26", batch)
        print(attempt, db.execute("SELECT COUNT(*), SUM(amount) FROM fact_sales").fetchone())
