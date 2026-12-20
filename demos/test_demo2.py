import pytest

from Demo2 import binary_search, filter_even_numbers


@pytest.mark.parametrize(
    ("values", "target", "expected"),
    [
        ([1, 3, 5, 8, 13, 21], 1, 0),
        ([1, 3, 5, 8, 13, 21], 8, 3),
        ([1, 3, 5, 8, 13, 21], 21, 5),
        ([1, 3, 5, 8, 13, 21], 10, -1),
        ([1, 3, 5, 8, 13, 21], 0, -1),
        ([1, 3, 5, 8, 13, 21], 22, -1),
        ([], 1, -1),
        ([5], 5, 0),
        ([5], 3, -1),
    ],
)
def test_binary_search(values, target, expected):
    assert binary_search(values, target) == expected


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([1, 2, 3, 4, 5], [2, 4]),
        ([1, 3, 5], []),
        ([], []),
        ([-4, -3, 0, 2], [-4, 0, 2]),
    ],
)
def test_filter_even_numbers(numbers, expected):
    assert filter_even_numbers(numbers) == expected
