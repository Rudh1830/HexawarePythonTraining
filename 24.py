#24: Emp id in list:
empids = [101, 102, 103, 104, 105]
tid = int(input("Enter the employee ID to search: "))

for emp_id in empids:
    if emp_id == tid:
        print(f"Employee ID {tid} found.")
        break
else:
    print(f"Employee ID {tid} not found.")