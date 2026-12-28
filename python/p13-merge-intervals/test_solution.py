from itertools import permutations

from solution import merge_outages


def test_short_outage_inside_a_long_one_does_not_shrink_it():
    outages = [("09:00", "12:00"), ("09:30", "10:00"), ("11:00", "11:30")]
    assert merge_outages(outages) == [("09:00", "12:00")]


def test_overlap_extends_the_period_and_a_gap_starts_a_new_one():
    outages = [("09:00", "10:00"), ("09:45", "10:30"), ("14:00", "14:20")]
    assert merge_outages(outages) == [("09:00", "10:30"), ("14:00", "14:20")]


def test_touching_outages_become_one():
    assert merge_outages([("09:00", "10:00"), ("10:00", "11:00")]) == [("09:00", "11:00")]


def test_report_order_does_not_matter():
    outages = [("09:00", "12:00"), ("09:30", "10:00"), ("12:00", "12:15"), ("14:00", "14:20")]
    for reordered in permutations(outages):
        assert merge_outages(reordered) == [("09:00", "12:15"), ("14:00", "14:20")]


def test_empty_and_duplicate_reports():
    assert merge_outages([]) == []
    assert merge_outages([("09:00", "10:00")] * 2) == [("09:00", "10:00")]
