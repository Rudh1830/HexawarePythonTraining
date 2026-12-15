
# ============================================================
# PROBLEM 5: ROLLING ASSESSMENT AVERAGE - SLIDING WINDOW
# ============================================================


def max_average(marks, k):
    if k <= 0 or k > len(marks):
        return None

    window_sum = sum(marks[i] for i in range(k))
    max_sum = window_sum

    for i in range(k, len(marks)):
        window_sum = window_sum - marks[i - k] + marks[i]
        max_sum = max(max_sum, window_sum)

    return max_sum / k
if __name__ == "__main__":
    print("\nPROBLEM 5: SLIDING WINDOW")
    marks = [60, 70, 80, 90, 50, 100, 85]
    k = 3
    print("Maximum average:", max_average(marks, k))