"""A LEFT JOIN built by hand with a dictionary, the way a database does a hash join."""

from collections import defaultdict


def left_join(left, right, key, right_columns):
    """Return every left row, once per matching right row, with `right_columns` added.

    A left row with no match appears once, with None in those columns.
    `right_columns` must not share a name with a left column.
    """
    matches = defaultdict(list)
    for row in right:
        if row[key] is not None:  # as in SQL, an empty key matches nothing
            matches[row[key]].append(row)  # a list, because a key can repeat

    no_match = [dict.fromkeys(right_columns)]
    return [
        {**row, **{column: match[column] for column in right_columns}}
        for row in left
        for match in matches.get(row[key], no_match)
    ]


if __name__ == "__main__":
    pets = [{"pet_id": 1, "name": "Biscuit"}, {"pet_id": 2, "name": "Olive"}, {"pet_id": 3, "name": "Ziggy"}]
    bookings = [
        {"pet_id": 1, "service": "bath"},
        {"pet_id": 1, "service": "nail trim"},
        {"pet_id": 2, "service": "haircut"},
    ]
    for joined in left_join(pets, bookings, key="pet_id", right_columns=["service"]):
        print(joined)
