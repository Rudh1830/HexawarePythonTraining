def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i  # Return index if found
    return -1         # Return -1 if not found


# Example usage
numbers = [24, 10, 45, 3, 18, 9]
target = 18

result = linear_search(numbers, target)
if result != -1:
    print(f"Linear Search: {target} found at index {result}")
else:
    print(f"Linear Search: {target} not found")
