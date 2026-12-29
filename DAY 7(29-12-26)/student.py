'''Student Information

Requirements:
1. Create variables for name, age, department and percentage.
2. Store appropriate values.
3. Print all four values.
4. Display the data type of each variable.

Student Name: priya
Age: 21
Department: B.Sc IT
Percentage: 85.5

Data Types:
<class 'str'>
<class 'int'>
<class 'str'>
<class 'float'>
'''


name = input("Student Name: ")
age = int(input("Age: "))
dept = input("Department: ")
per = float(input("Percentage: "))

print("========= STUDENT DETAILS ================")
print("Student Name:", name)
print("Age:", age)
print("Department:", dept)
print("Percentage:", per)
print("==========================================")
print(type(name))
print(type(age))
print(type(dept))
print(type(per))


