"""Sorting and numeric utility functions."""

# Refactored implementation.
def bubble_sort(values: list[int]) -> list[int]:
    """Return a sorted copy of values using bubble sort.

    Args:
        values: Integers to sort.

    Returns:
        The values in ascending order, without modifying the input list.
    """
    result = values.copy()
    n = len(result)

    for end in range(n - 1, 0, -1):
        swapped = False
        for index in range(end):
            if result[index] > result[index + 1]:
                result[index], result[index + 1] = result[index + 1], result[index]
                swapped = True
        if not swapped:
            break

    return result


# Simplified implementation.
def sum_of_squares(numbers: list[int]) -> int:
    """Return the sum of the squares of the integers in numbers.

    Args:
        numbers: Integers whose squares will be summed.

    Returns:
        The sum of the squared integers.
    """
    return sum(number ** 2 for number in numbers)

