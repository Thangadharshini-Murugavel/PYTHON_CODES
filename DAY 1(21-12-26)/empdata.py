basic_salary = "25000"
hra = "5000.50"
bonus = "2500"

basic_salary = int(basic_salary)
print(type(basic_salary))
hra = float(hra)
print(type(hra))
bonus = int(bonus)
print(type(bonus))

Total_Salary = basic_salary+hra+bonus
print(Total_Salary)
print(type(Total_Salary))

ten_per = Total_Salary*10/100
print(ten_per)
print(type(ten_per))


Final_Salary = Total_Salary+ten_per
print(Final_Salary)