def total(items):
    return sum(items)


def median(items):
    """Return the middle value of items."""
    ordered = sorted(items)
    middle = len(ordered) // 2
    if len(ordered) % 2:
        return ordered[middle]
    return (ordered[middle - 1] + ordered[middle]) / 2
