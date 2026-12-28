# The spending filter that loses good customers

**Level:** easy · **Topic:** filtering, grouping · **Runs on:** DuckDB (the query also runs in BigQuery)

## The question

A plant shop wants every member whose completed orders add up to at least $100. Cancelled orders do not count.

## The idea

There are two filters here, and they happen at different times.

`WHERE` checks **one row at a time**, before `GROUP BY` puts rows into groups. "Is this order completed?" is a question about one order.

`HAVING` checks **one group at a time**, after the totals are added up. "Did this member spend $100?" is a question about all their orders together.

## The gotcha

Put the $100 check in `WHERE` and Mia and Tom disappear:

```sql
WHERE status = 'completed'
    AND amount >= 100
GROUP BY member
```

This returns only Omar. Mia spent $115, but as two orders of $60 and $55. Each one fails the check on its own, so both are gone before anything is added up. The same happens to Tom's $75 and $25. There is no error to warn you: the query now answers "who placed a single order of $100 or more?"

Writing `WHERE SUM(amount) >= 100` does fail with an error, because the sum does not exist yet when `WHERE` runs.

## If the interviewer pushes further

- *Could the status filter go in `HAVING`?* Not as written. After grouping, a member can have several statuses, so `HAVING status = 'completed'` is an error.
- *What if a filter works in both places, such as `member <> 'Tom'`?* Use `WHERE`. It says what you mean, and it removes rows before the work of grouping them.

## Your turn

Change the query to list members with **at least two** completed orders, whatever they spent. Which line changes?
