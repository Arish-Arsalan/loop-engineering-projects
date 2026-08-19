import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "buggy_app"))

from calc import average, is_palindrome, dedupe_preserve_order


def test_average_basic():
    assert average([1, 2, 3, 4]) == 2.5


def test_average_empty_list_raises_cleanly():
    # A well-behaved average() should raise a clear error, not crash
    # with a raw ZeroDivisionError.
    try:
        average([])
        assert False, "expected a ValueError for an empty list"
    except ValueError:
        pass


def test_palindrome_ignores_case_and_spaces():
    assert is_palindrome("Race car") is True
    assert is_palindrome("hello") is False


def test_dedupe_preserves_first_seen_order():
    assert dedupe_preserve_order([3, 1, 3, 2, 1]) == [3, 1, 2]