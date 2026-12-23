'''Inheritance – Problem 2: Person and Student
Create two classes.

Parent class: Person
- Constructor with name and age.
- Method display() → prints name and age.
Child class: Student
- Inherits from Person.
- Method study() → prints "Student is studying".'''

class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def display(self):
        print(f"My name is {self.name}")
        print(f"I am {self.age} years old")

class Student(Person):
    def study(self):
        print(f"{self.name} is studying")

s = Student("Kaviya",25)
s.display()
s.study()


