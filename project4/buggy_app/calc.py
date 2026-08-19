"""
A tiny utility module — on purpose, it has 3 bugs in it.
The fix loop's job: find them via the failing tests, fix them,
one at a time, in an isolated checkout, with a reviewer grading
each fix before it counts as done.
"""


def average(numbers):
    """Return the average of a list of numbers."""
    if not numbers:
        raise ValueError("cannot compute the average of an empty list")
    return sum(numbers) / len(numbers)


def is_palindrome(text):
    """Return True if text reads the same forwards and backwards."""
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


def dedupe_preserve_order(items):
    """Return items with duplicates removed, keeping first-seen order."""
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result