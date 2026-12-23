class Rectangle:
    def __init__(self,length,width):
        self.length = length
        self.width = width

    def calculate_area(self):
        print(f"The area of rectangle is : {self.length*self.width}")

r1 = Rectangle(5,4)
r1.calculate_area()