'''Problem 1 – Animal and Dog

Create two classes.

Parent class: Animal
- Constructor with name.
- Method eat() → prints "Eating food".
Child class: Dog
- Inherits from Animal.
- Method bark() → prints "Dog is barking".'''


class Animal:
    def __init__(self,name):
        self.name = name

    def eat(self):
        print(self.name," is Eating food")

class Dog(Animal):

    def bark(self):
        print(self.name," is barking")


d = Dog("Tommy")
d.bark()
d.eat()
