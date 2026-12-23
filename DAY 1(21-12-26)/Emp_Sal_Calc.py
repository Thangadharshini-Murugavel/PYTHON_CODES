basic_salary = float(input("Enter your Salary : "))
Hra = float(input("Enter your HRA : "))
Da = float(input("Enter your DA : "))
Deduction = float(input("Enter deduction amount: "))

gross_salary = basic_salary+Hra+Da
net_salary = gross_salary-Deduction

print()
print("====================================")
print("    Employee Salary Details")
print("====================================")
print()

print(f"Basic Salary\t: {basic_salary}\nHRA\t: {Hra}\nDA\t: {Da}\nDeduction\t: {Deduction}\nGross Salary\t: {gross_salary}\nnet salary\t: {net_salary}")