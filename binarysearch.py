def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid          # Target found
        elif arr[mid] < target:
            low = mid + 1       # Search right half
        else:
            high = mid - 1      # Search left half

    return -1                   # Target not found


# Example usage (list must be sorted)
sorted_numbers = [3, 9, 10, 18, 24, 45]
target = 18

result = binary_search(sorted_numbers, target)
if result != -1:
    print(f"Binary Search: {target} found at index {result}")
else:
    print(f"Binary Search: {target} not found")
