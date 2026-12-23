'''Inheritance – Problem 3: Vehicle and Car
Create two classes.

Parent class: Vehicle
- Constructor with brand.
- Method show_brand() → prints the brand.
Child class: Car
- Inherits from Vehicle.
- Constructor with brand and model.
- Method show_model() → prints the model.'''

class Vehicle:
    def __init__(self,brand,):
        self.brand = brand
        

    def show_brand(self):
        print("Brand : ",self.brand)

class Car(Vehicle):
    def __init__(self,brand,model=None):
        super().__init__(brand)
        self.model = model

    def show_brand_model(self):
        print("Brand : ",self.brand)
        print("Model : ",self.model)

c = Car("Mahindra")
c.show_brand()

c1 = Car("Mahindra","Thar")
c1.show_brand()
c1.show_brand_model()

