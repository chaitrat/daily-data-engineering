# A daily load you can safely run twice

**Level:** medium · **Topic:** idempotency, partitions, retries

## The situation

A nightly job loads yesterday's sales. At 2 a.m. it fails halfway and the scheduler retries it. If the job only appends, the retry double-counts sales, and someone finds out in a meeting.

## The design

```mermaid
flowchart LR
    A[Scheduler] -->|run for one date| B[Extract that day's rows]
    B --> C{Every row belongs to that day?}
    C -->|no| D[Fail loudly, change nothing]
    C -->|yes| E[Delete the day, then insert the day]
    E -->|one transaction| F[(fact_sales)]
    A -.->|retry with the same date| B
```

The job takes a **date** as input and replaces that whole date. Running it once or five times leaves the same table.

## Why this and not something else

| Option | Good when | Cost |
| --- | --- | --- |
| Append only | Raw event logs you dedupe later | Retries create duplicates |
| **Replace the partition** | Daily batches with a clear date | Rewrites the whole day for one late row |
| `MERGE` on a key | Large tables, few changed rows | Needs a reliable key, and a plain upsert misses rows deleted at the source |

## What breaks it

- Using `CURRENT_DATE` inside the job. Tomorrow's retry of yesterday's run would load the wrong day. Pass the date in.
- Deleting and inserting without a transaction. A crash in between leaves an empty day.
- Rows from the wrong day slipping into the batch. They would survive the delete on the next run, so the code rejects them.

## In BigQuery

Partition the table by `sale_date`, then write with `WRITE_TRUNCATE` to the partition `fact_sales$20261226`. In dbt, this is an incremental model with the `insert_overwrite` strategy.

## Your turn

A sale from three days ago arrives today. What would you change so it lands correctly?
