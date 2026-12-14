def calculator():
    while True:
        print("\n--- Calculator ---")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Exit")

        choice = int(input("Enter your choice : "))

        if choice == 5:
            print("Exiting... Goodbye!")
            break

        if choice in [1,2,3,4]:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            match choice:
                case 1:
                    print(f"Result: {num1} + {num2} = {num1 + num2}")
                case 2:
                    print(f"Result: {num1} - {num2} = {num1 - num2}")
                case 3:
                    print(f"Result: {num1} * {num2} = {num1 * num2}")
                case 4:
                    if num2 == 0:
                        print("Error: Division by zero is not allowed.")
                    else:
                        print(f"Result: {num1} / {num2} = {num1 / num2}")
        else:
            print("Invalid choice!...")

calculator()