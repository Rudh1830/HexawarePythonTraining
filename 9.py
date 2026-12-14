fruits = ["apple", "banana", "orange", "mango"]

fruit = input("Enter fruit name: ")

if fruit in fruits:
    print(fruit, "is available")
else:
    print(fruit, "is not available")