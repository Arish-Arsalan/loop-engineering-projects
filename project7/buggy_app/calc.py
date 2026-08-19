"""Three familiar functions, already fixed from prior projects — plus
one NEW function with a bug this project's demo "maker" genuinely
doesn't know how to fix. That's the point: watch what the loop does
when it can't actually solve the problem."""


def average(numbers):
    if not numbers:
        raise ValueError("cannot compute the average of an empty list")
    return sum(numbers) / len(numbers)


def is_palindrome(text):
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


def dedupe_preserve_order(items):
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def flaky_max(items):
    """Return the largest item. Has a real bug: crashes on an empty
    list, AND the demo 'maker' in broken_workflow.py has no fix on
    file for it. Do not fix this function directly — the point of
    this project is to watch the LOOP's behavior when it can't."""
    biggest = items[0]
    for item in items:
        if item > biggest:
            biggest = item
    return biggest