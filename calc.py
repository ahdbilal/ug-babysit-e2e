def total(items):
    return sum(items)


def average(items):
    """Return the mean of items."""
    if not items:
        return 0.0
    return total(items) / len(items)
