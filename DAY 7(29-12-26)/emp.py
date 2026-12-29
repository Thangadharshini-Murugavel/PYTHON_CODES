'''Employee Management 👩‍💻
Now create your own program with:
1. Employee list – 3 employees.
2. Add one employee using append().
3. Create an employee dictionary containing:
   - name
   - age
   - designation
   - salary
4. Add a city key.
5. Update the salary.
6. Display all employee details using a for loop.'''



employees = ["Priya", "Ramya", "Kavya"]

# Add a new employee
employees.append("Divya")

print("Employee List:")
print(employees)

# Employee dictionary
employee = {
    "name": "Priya",
    "age": 21,
    "designation": "Software developer",
    "salary": 85000
}

# Add a new key
employee["city"] = "Salem"

# Update salary
employee["salary"] = 90000

print("\nEmployee Details:")

for key, value in employee.items():
    print(key, ":", value)