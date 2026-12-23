class Student:
    def __init__(self,marks):
        self.__marks = marks

    def set_marks(self, marks):
        if isinstance(marks, (int, float)) and not isinstance(marks, bool) and 0 <= marks <= 100:
            self.__marks = marks
            return "Marks Updated"
        else:
            return "Invalid Input"

    def get_marks(self):
        return "Mark : "+str(self.__marks)

s1 = Student(45)
print(s1.get_marks())
print(s1.set_marks(52))
print(s1.get_marks())
print(s1.set_marks("Hello"))
print(s1.get_marks())
