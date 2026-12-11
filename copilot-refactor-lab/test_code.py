import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([5, 1, 4, 2, 8], [1, 2, 4, 5, 8]),
        ([3, 1, 3], [1, 3, 3]),
        ([], []),
        ([1], [1]),
        ([1, 2, 3], [1, 2, 3]),
    ],
)
def test_bubble_sort(values: list[int], expected: list[int]) -> None:
    original = values.copy()

    assert bubble_sort(values) == expected
    assert values == original


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([1, 2, 3], 14),
        ([-2, 3], 13),
        ([], 0),
    ],
)
def test_sum_of_squares(numbers: list[int], expected: int) -> None:
    assert sum_of_squares(numbers) == expected