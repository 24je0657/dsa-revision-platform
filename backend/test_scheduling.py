import pytest
from scheduling import next_interval


def test_again_resets_to_one_day():
    assert next_interval(8, "again") == 1

def test_hard_keeps_interval():
    assert next_interval(4, "hard") == 4

def test_good_doubles_interval():
    assert next_interval(4, "good") == 8

def test_easy_triples_interval():
    assert next_interval(4, "easy") == 12

def test_new_item_starts_from_one_day():
    assert next_interval(1, "good") == 2
    assert next_interval(1, "easy") == 3

def test_unknown_rating_raises():
    with pytest.raises(ValueError):
        next_interval(1, "perfect")