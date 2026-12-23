'''Inheritance – Problem 5: Multilevel Inheritance
Let's practise Multilevel Inheritance.

Create three classes.

Parent class: Person
- Constructor with name.
- Method show_name() → prints the name.
Child class: Employee
- Inherits from Person.
- Constructor with name and employee_id.
- Use super() to call the parent constructor.
- Method show_employee_id() → prints the employee ID.
Child class: Developer
- Inherits from Employee.
- Constructor with name, employee_id, and language.
- Use super() to call the parent constructor.
- Method show_language() → prints the programming language.'''


class Person:
    def __init__(self,name):
        self.name = name

    def show_name(self):
        print("Person name: ",self.name)

class Employee(Person):
    def __init__(self,name,employee_id):
        super().__init__(name)
        self.employee_id = employee_id

    def show_employee_id(self):
        print("Employee ID: ",self.employee_id)

class Developer(Employee):
    def __init__(self,name,employee_id,language):
            super().__init__(name,employee_id)
            self.language = language

    def show_language(self):
         print("Language : ",self.language)

d = Developer("Tanvi",20200,"Tamil")
d.show_name()
d.show_employee_id()
d.show_language()
