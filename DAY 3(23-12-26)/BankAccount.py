class BankAccount:
    

    def __init__(self):
        self.__bal = 50000
        
        

    def deposit(self,amt):
        if isinstance(amt,(int,float)) and not isinstance(amt,bool) and amt>0:
            self.__bal += amt
            return f"{amt} Amount deposited successfully"
        else:
            return "Invalid Input"

    def withdraw(self,amt):
        if isinstance(amt,(int,float)) and not isinstance(amt,bool) and amt>0 :
             if amt <= self.__bal:
                    self.__bal -= amt
                    return f"{amt} Amount Withdrawal successfull"
                    
                    
             else:
                          return "Insufficient Balance"
        else:
            return "Invalid Input"
        

    def getbalance(self):
         return "Current Balance : "+str(self.__bal)

b1 = BankAccount()
print(b1.deposit(5500))
print(b1.getbalance())
print(b1.withdraw(500))
print(b1.getbalance())
print(b1.deposit(-500))
print(b1.deposit("Hello"))
print(b1.deposit(True))
print(b1.withdraw(100000))
print(b1.withdraw(-200))
print(b1.getbalance())
        