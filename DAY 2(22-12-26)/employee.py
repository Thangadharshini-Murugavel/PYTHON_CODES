class employee:
    def __init__(self,emp,salary):
        self.emp = emp
        self.salary = salary
        

    def display_details(self):
        print("=====EMPLOYEE DETAILS======")
        print("Employee : ",self.emp)
        print("Salary   : ",self.salary)
        


e1 = employee("Tara",100000)
e1.display_details()
