'''Create an Employee Performance Analyzer.

Requirements:
1. Create a list containing 4 employee dictionaries.
2. Each employee must have:
   - name
   - salary
   - performance (score out of 100)
3. Define a function called display_employees() to display all employees using a for loop.
4. Define another function called check_performance() to check each employee's performance.
5. Apply these conditions:
   - Score >= 80 → Excellent
   - Score >= 60 → Good
   - Score below 60 → Needs Improvement
6. Return the performance result from the function.'''

employees = [
    {"name": "Arun", "salary": 30000, "score": 90},
    {"name": "Priya", "salary": 35000, "score": 75},
    {"name": "Ramya", "salary": 28000, "score": 45},
    {"name": "Kavya", "salary": 40000, "score": 85}
]

def display_employees():
    print("======Employee Details==========")
    for emp in employees:
        print()
        print("Name : ",emp["name"])
        print("Salary : ",emp["salary"])
        print("Performance : ",emp["score"])
        print()

def check_performance():
    print("======Employee Performance==========")
    for e in employees:
        if e["score"]>=80:
            print()
            print("Name : ",e["name"])
            print("Performance: Excellent")
            print()
        elif e["score"]>=60:
            print()
            print("Name : ",e["name"])
            print("Performance: Good")
            print()

        else:
            print()
            print("Name : ",e["name"])
            print("Performance: Needs improvement")
            print()



display_employees()
check_performance()
                    


       
