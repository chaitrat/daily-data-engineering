# Merge overlapping time ranges

**Level:** medium · **Topic:** sorting, intervals

## The question

Three monitors watch the same data pipeline, and each one logs when it saw an outage. Their reports overlap. Return the separate periods when the pipeline was down, so that no minute is counted twice.

Each outage is a `(start, end)` pair on the same day, such as `("09:00", "12:00")`. If one ends exactly when the next starts, treat them as one outage. Times always have two-digit hours, so they sort correctly as text.

## The idea

Sort by start time. Now each outage can only do one of two things:

- **Start before the current period ends, or just as it ends.** It overlaps, so it joins that period.
- **Start later.** There is a gap, so it begins a new period.

After sorting, you only ever compare with the last period. The sort is the slow part, at O(n log n) time. The walk through the list is a single pass.

## The gotcha

When two outages overlap, it is tempting to take the newer one's end:

```python
merged[-1][1] = end
```

That works until a short outage sits **inside** a long one:

```python
[("09:00", "12:00"), ("09:30", "10:00"), ("11:00", "11:30")]

# wrong: [("09:00", "10:00"), ("11:00", "11:30")]   90 minutes down
# right: [("09:00", "12:00")]                      180 minutes down
```

The second outage pulls the end back from 12:00 to 10:00, and half the downtime vanishes. Starting later does not mean ending later, so keep the larger end with `max`.

## If the interviewer pushes further

- *What if an outage crosses midnight?* Use full timestamps. `"23:50"` to `"00:10"` looks as if it ends before it starts.
- *The SQL version?* For each row, find the latest end among all earlier rows with `MAX(...) OVER (...)`. If the row starts later than that, flag it as a new period. A running total of the flags numbers the periods, ready for `GROUP BY`.

## Your turn

What changes if outages that only touch, such as 09:00 to 10:00 and 10:00 to 11:00, should stay separate?
