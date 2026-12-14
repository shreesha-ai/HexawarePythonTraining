emp_ids = [101, 102, 103, 104, 105]
search_id = int(input("Enter the employee ID to search: "))
for emp in emp_ids:
    if emp == search_id:
        print("Employee ID found:", emp)
        break
else:
    print("Employee ID not found")