from solution import latest_per_key


def dedupe(rows):
    return latest_per_key(rows, key="id", updated_at="ts")


def test_newest_wins_even_when_it_arrives_first():
    rows = [{"id": 1, "ts": "2026-12-09"}, {"id": 1, "ts": "2026-12-01"}]
    assert dedupe(rows) == [{"id": 1, "ts": "2026-12-09"}]


def test_tie_goes_to_the_later_arrival():
    rows = [{"id": 1, "ts": "2026-12-09", "v": "old"}, {"id": 1, "ts": "2026-12-09", "v": "new"}]
    assert dedupe(rows)[0]["v"] == "new"


def test_keys_do_not_mix_and_empty_is_fine():
    assert len(dedupe([{"id": 1, "ts": "a"}, {"id": 2, "ts": "a"}])) == 2
    assert dedupe([]) == []
