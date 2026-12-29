# Daily Data Engineering

![tests](https://github.com/chaitrat/daily-data-engineering/actions/workflows/tests.yml/badge.svg)

Small, tested SQL, Python and pipeline lessons. Each one takes one idea, shows the mistake people make with it, and answers the follow-up an interviewer would ask.

Most are deliberately easy. The basics are what break in production.

**Start here:** [A daily load you can safely run twice](system-design/d01-idempotent-daily-load) · [The LEFT JOIN that quietly drops customers](sql/s01-left-join-keeps-everyone)

## Lessons

<!-- lessons:start -->

### System design and pipelines

| Lesson | Topic | Level |
| --- | --- | --- |
| [A daily load you can safely run twice](system-design/d01-idempotent-daily-load) | A daily load you can safely run twice | medium |

### SQL

| Lesson | Topic | Level |
| --- | --- | --- |
| [The LEFT JOIN that quietly drops customers](sql/s01-left-join-keeps-everyone) | LEFT JOIN: filter in ON vs WHERE | easy |
| [The spending filter that loses good customers](sql/s02-where-vs-having) | WHERE vs HAVING | easy |
| [Three ways to count, three different answers](sql/s03-count-star-vs-count-column) | COUNT(*) vs COUNT(column) vs COUNT(DISTINCT) | easy |

### Python

| Lesson | Topic | Level |
| --- | --- | --- |
| [Keep the latest record per key](python/p01-latest-record-per-key) | Keep the latest record per key | easy |
| [Build a LEFT JOIN by hand](python/p03-hash-join-from-scratch) | Build a LEFT JOIN by hand with dictionaries | medium |
| [Merge overlapping time ranges](python/p13-merge-intervals) | Merge overlapping time ranges | medium |

<!-- lessons:end -->

## Run it

```bash
pip install -r requirements.txt
pytest
```

SQL runs on [DuckDB](https://duckdb.org), so there is nothing to set up and no cloud bill. Every SQL lesson is checked against an expected result, and every Python file has tests.

## One engineer, one early-rising robot

Every morning an AI agent I set up gets to work. It takes the next topic from my list, drafts a lesson, then tries to break its own code.

After that it's my turn. I treat it like an eager new teammate: read the work, question it, and decide what ships. Nothing goes live here without a review.

All the data is made up, including the coffee shop.

## Author

**Chaitra Kulkarni**, data engineer. [LinkedIn](https://www.linkedin.com/in/chaitra-kulkarni/)
