'''Employee Salary Calculator
P3 – Practice
Create a program with the following requirements:
1. Define a function called employee_details().
2. Accept employee name, designation and basic salary as parameters.
3. Define another function called calculate_salary().
4. Accept basic salary and bonus.
5. Calculate total salary using return.
6. Display employee details and total salary.'''

def employee_details(employee_name,designation,basic_salary,bonus):
    print("=======Employee details===========")
    print("Employee name: ",employee_name)
    print("Designation  : ",designation)
    print("Basic Salary : ",basic_salary)
    print("Bonus        : ",bonus)

def calculate_salary(basic_salary,bonus):
    return basic_salary+bonus


ename = input("Employee name:  ")
desig = input("Designation  : ")
basic_sal = int(input("Basic Salary : "))
bon = int(input("Bonus : "))

employee_details(ename, desig, basic_sal, bon)

total = calculate_salary(basic_sal, bon)

print("Total Salary:", total)