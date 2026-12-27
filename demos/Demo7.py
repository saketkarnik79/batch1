# Function to calulate the factorial of a number without using recursion
def factorial(n):
    if n < 0:
        return "Factorial is not defined for negative numbers."
    elif n == 0 or n == 1:
        return 1
    else:
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result

# Function to calulate the factorial of a number using recursion
def factorial_recursive(n):
    if n < 0:
        return "Factorial is not defined for negative numbers."
    elif n == 0 or n == 1:
        return 1
    else:
        return n * factorial_recursive(n - 1)

# Example usage
number = 5
result = factorial(number)
print(f"The factorial of {number} is {result}.")

result_recursive = factorial_recursive(number)
print(f"The factorial of {number} (recursive) is {result_recursive}.")

# Variable naming
# Comment describing data to be stored
# List of user's favorite books
favorite_books = ["To Kill a Mockingbird", "1984", "The Great Gatsby", "Pride and Prejudice"]

# Implement bubble sort algorithm
# 1. Iterate through the list n-1 times.
# 2. For each iteration:
#    a. Compare adjacent elements.
#    b. Swap them if they are in the wrong order.
# 3. The largest unsorted element "bubbles up" to its correct position
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        # Track if a swap was made
        swapped = False
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                # Swap if the element found is greater than the next element
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swapped = True
        # If no two elements were swapped by inner loop, then break
        if not swapped:
            break
    return arr