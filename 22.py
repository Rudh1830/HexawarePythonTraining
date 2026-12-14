n = int(input("Enter a positive integer: "))
if n < 1:
    print("Please enter a positive integer.")
else:
    total_sum = sum(range(1, n + 1))
    print(f"The sum of the first {n} natural numbers is: {total_sum}")
