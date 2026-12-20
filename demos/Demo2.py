def binary_search(values, target):
    """
    Perform binary search on a sorted list.

    Args:
        values (list): A sorted list of elements to search.
        target: The value to search for.

    Returns:
        int: The index of the target if found, otherwise -1.
    """
    low, high = 0, len(values) - 1

    while low <= high:
        mid = (low + high) // 2

        if values[mid] == target:
            return mid
        if values[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1  # Not found

# Write a Python function to filter and return even numbers from a given list.
# - Make sure to include a docstring that describes the function's purpose and parameters.
# - Make a call to the function with a sample list of numbers and print the result.

def filter_even_numbers(numbers):
    """Return the even numbers from a list."""
    return [number for number in numbers if number % 2 == 0]
# Optimize filter_even_numbers function

numbers = [1, 3, 5, 8, 13, 21, 34, 55, 89]
print(filter_even_numbers(numbers))
print(binary_search(numbers, 8))   # 3
print(binary_search(numbers, 10))  # -1

print(filter_even_numbers(numbers))  # [8, 34]