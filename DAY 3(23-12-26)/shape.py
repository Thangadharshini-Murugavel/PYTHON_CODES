"""Problem 2: Shape Calculator
Abstraction + Method Overriding + Polymorphism
This problem is important because it combines three concepts.
Requirements
1. Abstract parent class: Shape
- Import ABC and abstractmethod from abc.
- Inherit from ABC.
- Create an abstract method area().
2. Child class: Rectangle
- Inherits from Shape.
- Constructor with length and width.
- Implement area() to calculate:
\[
Area = length \times width
\]

3. Child class: Circle
- Inherits from Shape.
- Constructor with radius.
- Implement area() to calculate:
\[
Area = \pi \times radius^2
\]

Use 3.14 for π."""


from abc import ABC, abstractmethod

class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):

    def __init__(self,length,width):
        self.length = length
        self.width = width

    def area(self):
        return self.length*self.width

class Circle(Shape):

    pi = 3.14

    def __init__(self,r):
        self.r = r

     
    def area(self):
        return Circle.pi * self.r**2


shapes = [Rectangle(10, 5), Circle(7)]

for shape in shapes:
    print(shape.area())


    
