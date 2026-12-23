'''Parent class: Animal
- Constructor with name.
- Method sound() → prints "Animal makes a sound".
Child class: Cat
- Inherits from Animal.
- Constructor with name and color.
- Use super() to call the parent constructor.
- Override the sound() method → prints "Cat meows".
- Method show_color() → prints the cat's color.'''

class Animal:
    def __init__(self,name):
        self.name = name

    def sound(self):
        print("Animal name: ",self.name)
        print("Animal makes a sound")

class Cat(Animal):
    def __init__(self,name,color=None):
        super().__init__(name)
        self.color = color

    def sound(self):
        super().sound()
        print("Cat meows")

    def show_color(self):
        print("Animal  name: ",self.name)
        print("Animal color: ",self.color)

c = Cat("Tommy","Red")
c.sound()
c.show_color()