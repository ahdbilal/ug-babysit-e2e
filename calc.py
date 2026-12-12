def total(items):
    return sum(items)


def median(items):
    """Return the middle value of items."""
    middle = len(items) // 2
    return sorted(items)[middle]
