class Student:

    college = "ABC College"

    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    
    def display(self):
        print("Name:", self.name)
        print("Roll no:", self.roll_no)
        print("Marks:", self.marks)
        print("College:", self.college)

    @classmethod
    def change_college(cls, college_name):
        cls.college = college_name
        print("College name updated")

    
    @staticmethod
    def validate_marks(marks):
        if isinstance(marks, (int, float)) and not isinstance(marks, bool) and 0 <= marks <= 100:
            return "Valid marks"
        return "Invalid marks"


s = Student("Priya", 50505, 45)

s.display()

Student.change_college("SRS")

s.display()

print(Student.validate_marks(45))