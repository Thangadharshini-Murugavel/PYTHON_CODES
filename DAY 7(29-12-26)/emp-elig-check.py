'''Employee Eligibility Checker
Your practice challenge
Create an Employee Eligibility Checker.

Requirements:
1. Get employee name.
2. Get employee age.
3. Get employee salary.
4. Check the following conditions:
   - Age must be 18 or above.
   - Salary must be 20,000 or above.
5. If both conditions are satisfied, display Eligible Employee.
6. Otherwise, display Not Eligible Employee.
7. Display the reason for rejection when the employee is not eligible.'''

emp_name = input("Employee Name: ")
emp_age = int(input("Employee Age: "))
emp_sal = int(input("Employee Salary: "))


if emp_age >= 18 and emp_sal >= 20000:
    print("Eligible Employee")
else:
    print("Not Eligible Employee")

    if emp_age < 18:
        print("Reason: Age requirement not satisfied.")

    if emp_sal < 20000:
        print("Reason: Salary requirement not satisfied.")