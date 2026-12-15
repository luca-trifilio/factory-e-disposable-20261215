def page_count(item_count: int, page_size: int) -> int:
    """Count the pages needed for a nonnegative item count and positive page size."""
    if item_count < 0 or page_size <= 0:
        raise ValueError("invalid item count or page size")
    return (item_count + page_size - 1) // page_size
