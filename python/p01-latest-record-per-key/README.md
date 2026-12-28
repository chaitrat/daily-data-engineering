# Keep the latest record per key

**Level:** easy · **Topic:** dictionaries, deduplication

## The question

A source system sends the same customer more than once as details change. Return one record per customer: the most recent.

## The idea

A dictionary holds one value per key. Walk through the records once, and replace the stored one only when the new one is at least as recent.

One pass over the data is O(n) time. Memory grows with the number of distinct keys, not the number of records.

## The gotcha

`latest[k] = record` with no check also passes a lazy test, because it keeps whatever arrived **last**. Data often arrives out of order, so last to arrive is not always newest. The first test covers exactly that.

The dates here are ISO strings (`2026-12-09`), which sort correctly as text. `12/9/2026` would not.

## If the interviewer pushes further

- *The SQL version?* `ROW_NUMBER() OVER (PARTITION BY id ORDER BY updated_at DESC)`, then keep row 1.
- *What if the file is bigger than memory?* Split it by a hash of the key and dedupe each part separately.

## Your turn

What would you change so that on a tie the **first** arrival wins?
