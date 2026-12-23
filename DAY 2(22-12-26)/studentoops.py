class student:
    college = "ABC College"

    def __init__(self,name,age):
        self.name = name
        self.age = age

    def display_details(self):
        print("======Student details=========")
        print("STUDENT NAME: ",self.name)
        print("STUDENT  AGE: ",self.age)
        print("COLLEGE NAME: ",self.college)

s1 = student("priya",21)
s1.display_details()

s2 = student("priya",21)
s2.display_details()

