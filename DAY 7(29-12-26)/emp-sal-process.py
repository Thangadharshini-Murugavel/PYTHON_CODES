'''Employee Salary Processing
Your practice challenge
Create a Python program with the following requirements:
1. Create a list of 5 employee salaries.
2. Use a for loop to display every salary.
3. Calculate the total salary.
4. Calculate the average salary.
5. Count how many employees earn more than ₹30,000.
6. Use a while loop to display employee numbers from 1 to 5.'''

emp_sal = [55000,56000,45000,120000,50000]

total_sal = 0
for emp in emp_sal:
    print(emp)
    total_sal += emp
print("Total Salary:", total_sal)

count = len(emp_sal)

avg_sal = total_sal/count
print("Average Salary: ",avg_sal)
count30k = 0
for em in emp_sal:
    if em > 30000:
        count30k+=1

print("Count of salary above 30k: ",count30k)

i = 1

while i <= 5:
    print("Employee number:", i)
    i += 1



