# Three ways to count, three different answers

**Level:** easy · **Topic:** counting, NULL · **Runs on:** DuckDB (the query also runs in BigQuery)

## The question

A climbing company has two gyms and logs one row per visit. Members have a `member_id`. Visitors on a day pass do not, so theirs is NULL, meaning no value. For each gym, show the number of visits, the number of visits made by members, and how many different members came.

## The idea

Each `COUNT` answers its own question:

- `COUNT(*)` counts **rows**. NULLs do not matter.
- `COUNT(member_id)` counts **rows where `member_id` is not NULL**.
- `COUNT(DISTINCT member_id)` counts **different values**, and also leaves out NULL.

| gym | visits | member_visits | different_members |
| --- | --- | --- | --- |
| Eastside | 5 | 4 | 2 |
| Riverside | 4 | 2 | 2 |

## The gotcha

`COUNT(member_id)` reads like "count the members", so it is easy to write this:

```sql
SELECT gym, COUNT(member_id) AS members
FROM visits
GROUP BY gym
```

It says Eastside has 4 members. It has 2. Member 11 came three times and was counted three times.

Riverside makes the bug hard to spot. There the wrong query returns 2, which is correct, because nobody came twice. Check only that gym and the query looks fine.

## If the interviewer pushes further

- *Can you add up `different_members` to get the company total?* No. That gives 4, but there are only 3 members, because member 11 uses both gyms. Run `COUNT(DISTINCT member_id)` again without the `GROUP BY`.
- *What if the table has billions of rows?* An exact distinct count has to remember every value it has seen. If a small error is fine, `APPROX_COUNT_DISTINCT(member_id)` uses far less memory. DuckDB and BigQuery both have it.

## Your turn

Add a column with the number of day-pass visits, using only the counts you already have. What do you write?
