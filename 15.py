marks = float(input("Enter the student's marks (0-100): "))

if 90 <= marks <= 100:
    print("Grade: A")
elif 75 <= marks <= 89:
    print("Grade: B")
elif 60 <= marks <= 74:
    print("Grade: C")
elif 40 <= marks <= 59:
    print("Grade: D")
elif 0 <= marks < 40:
    print("Grade: Fail")
else:
    print("Invalid marks entered. Please enter a value between 0 and 100.")
