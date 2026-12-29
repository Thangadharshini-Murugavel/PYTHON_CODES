'''
Employee Data Processing System

Write these three functions:
1. display_employees() – Display all employee details using a loop.
2. get_high_salary_employees() – Return employees earning above ₹30,000.
3. calculate_total_salary() – Return the total salary of all employees.
Expected results:
- Total employees: 4
- High-salary employees: Priya and Kavya
- Total salary: ₹1,50,000'''

employees = [
    {"id": 1, "name": "Arun", "salary": 30000},
    {"id": 2, "name": "Priya", "salary": 45000},
    {"id": 3, "name": "Ramya", "salary": 25000},
    {"id": 4, "name": "Kavya", "salary": 50000}
]

def display_employees():
    print("====== Employee Details =======")
    for emp in employees:
        print("ID     : ",emp["id"])
        print("Name   : ",emp["name"])
        print("Salary : ",emp["salary"])
        print()

def get_high_salary_employees():
    print("======== High Salary Employees ============")
    for e in employees:
        if e["salary"]>30000:
            print(e["name"])
            

def calculate_total_salary():
    total = 0
    for em in employees:
        total+=em["salary"]

    total_sal = total
    print()
    print("Total salary: ",total_sal)


display_employees()
get_high_salary_employees()
calculate_total_salary()




