"""Same functions as prior projects. This copy is already fixed
(all tests pass) so the doorbell's default reaction is a clean PASS —
break something here to see it react with a FAIL instead."""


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