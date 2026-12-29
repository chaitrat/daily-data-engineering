from solution import left_join

PETS = [{"pet_id": 1, "name": "Biscuit"}, {"pet_id": 2, "name": "Olive"}, {"pet_id": 3, "name": "Ziggy"}]


def join(pets, bookings):
    rows = left_join(pets, bookings, key="pet_id", right_columns=["service"])
    return [(row["name"], row["service"]) for row in rows]


def test_repeated_key_returns_every_match_and_unmatched_rows_stay():
    bookings = [
        {"pet_id": 1, "service": "bath"},
        {"pet_id": 1, "service": "nail trim"},
        {"pet_id": 2, "service": "haircut"},
    ]
    assert join(PETS, bookings) == [
        ("Biscuit", "bath"),
        ("Biscuit", "nail trim"),
        ("Olive", "haircut"),
        ("Ziggy", None),
    ]


def test_right_row_with_no_left_match_is_dropped():
    assert join(PETS[:1], [{"pet_id": 99, "service": "bath"}]) == [("Biscuit", None)]


def test_missing_keys_do_not_match_each_other():
    walk_in = [{"pet_id": None, "name": "Pickle"}]
    assert join(walk_in, [{"pet_id": None, "service": "bath"}]) == [("Pickle", None)]


def test_empty_inputs():
    assert join([], [{"pet_id": 1, "service": "bath"}]) == []
    assert join(PETS[:1], []) == [("Biscuit", None)]


def test_inputs_are_not_changed():
    pets = [{"pet_id": 1, "name": "Biscuit"}]
    join(pets, [{"pet_id": 1, "service": "bath"}])
    assert pets == [{"pet_id": 1, "name": "Biscuit"}]
