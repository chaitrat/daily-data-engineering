"""Keep only the newest record for each key."""


def latest_per_key(records, key, updated_at):
    """Return one record per key: the one with the largest `updated_at`.

    On a tie the record seen last wins, because a later arrival is usually a correction.
    """
    latest = {}
    for record in records:
        k = record[key]
        if k not in latest or record[updated_at] >= latest[k][updated_at]:
            latest[k] = record
    return list(latest.values())


if __name__ == "__main__":
    rows = [
        {"id": 1, "city": "Austin", "updated_at": "2026-12-01"},
        {"id": 2, "city": "Dallas", "updated_at": "2026-12-03"},
        {"id": 1, "city": "Frisco", "updated_at": "2026-12-09"},
    ]
    for row in latest_per_key(rows, key="id", updated_at="updated_at"):
        print(row)
