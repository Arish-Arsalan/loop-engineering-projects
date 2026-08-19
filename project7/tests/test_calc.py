import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "buggy_app"))

from calc import average, is_palindrome, dedupe_preserve_order, flaky_max


def test_average_basic():
    assert average([1, 2, 3, 4]) == 2.5


def test_average_empty_list_raises_cleanly():
    try:
        average([])
        assert False
    except ValueError:
        pass


def test_palindrome_ignores_case_and_spaces():
    assert is_palindrome("Race car") is True


def test_dedupe_preserves_first_seen_order():
    assert dedupe_preserve_order([3, 1, 3, 2, 1]) == [3, 1, 2]


def test_flaky_max_handles_empty_list():
    # This is the one the demo maker has no fix for. It will stay
    # failing no matter how many times broken_workflow.py retries it.
    try:
        flaky_max([])
        assert False, "expected a ValueError for an empty list"
    except ValueError:
        pass