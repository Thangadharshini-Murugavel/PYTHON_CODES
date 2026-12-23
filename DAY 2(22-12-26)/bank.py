class BankAccount:
    def __init__(self,amt,):
        self.__bal = amt

    def deposit(self,amt):
       self. __bal += amt
       print("balance : ",self.__bal)

    def withdrawal(self,amt):
        self.__bal -= amt

    def showbal(self):
        print("The balance : ",self.__bal)

b1 = BankAccount(5000)
b1.deposit(550)