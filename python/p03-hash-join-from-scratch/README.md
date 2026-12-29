# Build a LEFT JOIN by hand

**Level:** medium · **Topic:** dictionaries, joins

## The question

A pet groomer has a list of pets and a list of bookings. Join them on `pet_id` without pandas or SQL. Every pet must appear, with one row per booking. A pet with no bookings appears once, with `None` for the service.

## The idea

The slow way compares every pet with every booking. With 1,000 pets and 10,000 bookings, that is 10 million comparisons.

A **hash join** does it in two passes:

1. **Build.** Walk the bookings once and store them in a dictionary, grouped by `pet_id`.
2. **Probe.** Walk the pets once and look each one up.

A dictionary lookup takes about the same time however big the dictionary is. So the work grows with pets + bookings + rows returned, not pets × bookings.

## The gotcha

The natural first try stores one booking per key:

```python
by_pet = {row["pet_id"]: row for row in bookings}
```

A dictionary keeps one value per key, so a second booking for the same pet replaces the first. Biscuit booked a bath and a nail trim:

```python
# wrong: Biscuit nail trim, Olive haircut, Ziggy None                 3 rows
# right: Biscuit bath, Biscuit nail trim, Olive haircut, Ziggy None   4 rows
```

The bath is gone, with no error. The wrong answer even looks tidy: three pets, three rows. Store a **list** of rows per key instead.

## If the interviewer pushes further

- *What if `pet_id` is `None` on both sides?* In Python, `None == None` is true, so they would match. In SQL, NULL never equals NULL. The code skips `None` keys to behave like SQL.
- *Which table goes in the dictionary?* Usually the smaller one, because it has to fit in memory. Here it is the right one, because walking the left one makes it easy to keep every left row.

## Your turn

Look at the `.get(...)` call in `solution.py`. Which one argument would you change to turn this into an INNER JOIN, where pets with no bookings are left out?
