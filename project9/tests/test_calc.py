import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "buggy_app"))

from calc import square


def test_square_positive():
    assert square(4) == 16


def test_square_zero():
    assert square(0) == 0

def test_square_negative():
    assert square(-3) == 9