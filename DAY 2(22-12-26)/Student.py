class student:
    def __init__(self,name,age,course):
        self.name = name
        self.age = age
        self.course = course

    def display_details(self):
        print("=====STUDENT DETAILS======")
        print("Name   : ",self.name)
        print("Age    : ",self.age)
        print("Course : ",self.course)


s1 = student("Priya",21,"B.sc IT")
s1.display_details()
