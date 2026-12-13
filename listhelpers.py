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


def flatten(nested):
    """Flatten one level of nesting into a list.

    >>> flatten([[1, 2], [3], []])
    [1, 2, 3]
    >>> flatten([(1, [2]), 'ab'])
    [1, [2], 'a', 'b']
    >>> flatten([])
    []
    """
    return [item for inner in nested for item in inner]


def unique(seq):
    """Return the hashable items of seq in first-seen order, without repeats.

    >>> unique([3, 1, 3, 2, 1])
    [3, 1, 2]
    >>> unique("abracadabra")
    ['a', 'b', 'r', 'c', 'd']
    >>> unique([])
    []
    """
    return list(dict.fromkeys(seq))


if __name__ == "__main__":
    import doctest
    doctest.testmod()
