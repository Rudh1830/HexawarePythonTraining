def quick_sort_loop(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[0]  # First element as pivot
    left = []
    right = []

    for x in arr[1:]:
        if x <= pivot:
            left.append(x)
        else:
            right.append(x)

    return quick_sort_loop(left) + [pivot] + quick_sort_loop(right)

# Example usage
numbers = [38, 27, 43, 3, 9, 82, 10]
print("Sorted (Loop):", quick_sort_loop(numbers))
