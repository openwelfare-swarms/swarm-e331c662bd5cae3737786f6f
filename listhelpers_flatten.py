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


if __name__ == "__main__":
    import doctest
    doctest.testmod()
