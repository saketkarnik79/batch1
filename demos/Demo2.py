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


numbers = [1, 3, 5, 8, 13, 21]
print(binary_search(numbers, 8))   # 3
print(binary_search(numbers, 10))  # -1

