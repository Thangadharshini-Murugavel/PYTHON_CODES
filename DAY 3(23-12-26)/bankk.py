'''P3 – Advanced Bank Account Challenge
Combine Encapsulation + Inheritance + Class Variables + Class Methods + Static Methods + Method Overriding.
Requirements
Parent class: BankAccount
1. Class variable bank_name = "ABC Bank".
2. Private variable __balance.
3. Constructor: account_holder, balance.
4. Methods: deposit(), withdraw(), get_balance().
5. Class method change_bank_name().
6. Static method validate_amount() – amount must be positive.
Child class: SavingsAccount
1. Inherit from BankAccount.
2. Add interest_rate.
3. Override withdraw() – withdrawal must not reduce balance below ₹1,000.
4. Use super() appropriately.
Test these cases:
- Deposit ₹2,000.
- Withdraw ₹1,500.
- Try withdrawing ₹10,000.
- Change bank name.
- Display final account details.'''

class BankAccount:
    bank_name = "ABC Bank"

    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.__balance = balance

    @staticmethod
    def validate_amount(amount):
        return isinstance(amount, (int, float)) and not isinstance(amount, bool) and amount > 0

    def deposit(self, amount):
        if BankAccount.validate_amount(amount):
            self.__balance += amount
            print("Deposit successful")
        else:
            print("Invalid deposit amount")

    def withdraw(self, amount):
        if BankAccount.validate_amount(amount) and amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawal successful")
        else:
            print("Invalid amount or insufficient balance")

    def get_balance(self):
        return self.__balance

    @classmethod
    def change_bank_name(cls, new_name):
        cls.bank_name = new_name


class SavingsAccount(BankAccount):

    def __init__(self, account_holder, balance, interest_rate):
        super().__init__(account_holder, balance)
        self.interest_rate = interest_rate

    def withdraw(self, amount):
        if not BankAccount.validate_amount(amount):
            print("Invalid withdrawal amount")
        elif self.get_balance() - amount >= 1000:
            super().withdraw(amount)
        else:
            print("Minimum balance of 1000 must be maintained")

    def display(self):
        print("\n--- Account Details ---")
        print("Account Holder:", self.account_holder)
        print("Bank Name:", self.bank_name)
        print("Balance:", self.get_balance())
        print("Interest Rate:", self.interest_rate)



s1 = SavingsAccount("Priya", 5000, 5)

s1.deposit(2000)
s1.withdraw(1500)
s1.withdraw(10000)

SavingsAccount.change_bank_name("SRS Bank")

s1.display()