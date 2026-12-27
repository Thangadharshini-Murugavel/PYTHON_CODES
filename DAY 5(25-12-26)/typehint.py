'''P7 – Employee Salary Calculator
Intermediate
Create a function calculate_salary().

Requirements:
1. Accept employee name (str).
2. Accept basic salary (float).
3. Accept bonus (float).
4. Return the total salary as float.
5. Use type hints for all parameters and the return type.
6. Display the employee name and total salary.'''

def calculate_salary(employee_name: str,basic_salary: float, bonus: float)->float:
    total_salary = basic_salary+bonus
    print("Employee name: ",employee_name)
    return total_salary

res = calculate_salary("Priya",56000.50,5000)
print("Total Salary: ",res)
