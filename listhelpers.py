"""Small list helpers: chunk, flatten, unique."""


def chunk(seq, n):
    """Split seq into lists of length n; the last may be shorter.

    >>> chunk([1, 2, 3, 4, 5], 2)
    [[1, 2], [3, 4], [5]]
    >>> chunk([], 3)
    []
    >>> chunk([1], 0)
    Traceback (most recent call last):
    ...
    ValueError: n must be >= 1
    """
    if n < 1:
        raise ValueError("n must be >= 1")
    items = list(seq)
    return [items[i:i + n] for i in range(0, len(items), n)]


if __name__ == "__main__":
    import doctest
    doctest.testmod()
