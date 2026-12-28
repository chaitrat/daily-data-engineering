# The LEFT JOIN that quietly drops customers

**Level:** easy · **Topic:** joins · **Runs on:** DuckDB (the query also runs in BigQuery)

## The question

A coffee shop wants every customer and how many orders they placed in December 2026. Customers with no December orders must still appear, with a 0.

## The idea

A LEFT JOIN keeps every row from the left table. When there is no match on the right, the right-hand columns come back as NULL.

`ON` decides **what counts as a match**. `WHERE` runs afterwards and **removes rows**.

## The gotcha

Put the date filter in `WHERE` and Ben and Dev disappear:

```sql
LEFT JOIN orders AS o ON c.customer_id = o.customer_id
WHERE o.order_date >= DATE '2026-12-01'
```

Dev's `order_date` is NULL, and `NULL >= anything` is not true, so his row is thrown away. The LEFT JOIN has turned into an INNER JOIN, with no error to warn you.

The second trap is `COUNT(*)`. It counts Dev's one all-NULL row as 1. `COUNT(o.order_id)` skips NULLs and gives 0.

## If the interviewer pushes further

- *When is a filter in `WHERE` right on a LEFT JOIN?* When it filters the left table, or when you want only the non-matches: `WHERE o.order_id IS NULL`.
- *Does this matter for INNER JOIN?* No. The result is the same in either place.

## Your turn

Change the query to list only customers with **no** December orders. Which one line do you add, and where?
