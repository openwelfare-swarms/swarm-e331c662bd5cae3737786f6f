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
