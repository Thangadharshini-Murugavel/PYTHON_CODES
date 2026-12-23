class Employee:
    def __init__(self):
        self.__salary = 50000

    def set_salary(self,amt):
        if isinstance(amt,(int,float)) and not isinstance(amt,bool) and amt>0:
            self.__salary = amt
            return "Salary updated succesful"
        return "Invalid Input"

    def get_salary(self):
        return f"Salary : {self.__salary}"

e1 = Employee()

print(e1.get_salary())

print(e1.set_salary(35000))
print(e1.get_salary())

print(e1.set_salary(-5000))
print(e1.set_salary("Hello"))
print(e1.get_salary())

    
