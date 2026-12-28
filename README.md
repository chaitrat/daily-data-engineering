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

### Python

| Lesson | Topic | Level |
| --- | --- | --- |
| [Keep the latest record per key](python/p01-latest-record-per-key) | Keep the latest record per key | easy |

<!-- lessons:end -->

## Run it

```bash
pip install -r requirements.txt
pytest
```

SQL runs on [DuckDB](https://duckdb.org), so there is nothing to set up and no cloud bill. Every SQL lesson is checked against an expected result, and every Python file has tests.

## How this repo is made

I set up a scheduled AI agent that drafts each lesson and runs its tests in a private workspace. I read every one before it is published here. **My take** sections are in my own words.

All data here is made up.

## Author

**Chaitra Kulkarni**, data engineer. [LinkedIn](https://www.linkedin.com/in/chaitra-kulkarni/)
