"""Account models: encapsulation, inheritance and polymorphism."""

from utils.validators import (
    InsufficientBalanceError,
    InvalidAmountError,
    InvalidTransferError,
    MinimumBalanceError,
    OverdraftLimitError,
    validate_amount,
)


class BankAccount:
    limit_error: type[InsufficientBalanceError] = InsufficientBalanceError
    limit_message = "Insufficient balance"

    def __init__(
        self,
        account_number: int,
        customer_id: str,
        account_type: str,
        initial_balance: int,
    ) -> None:
        if initial_balance < self._lowest_stored_balance():
            raise InvalidAmountError("Balance is below the permitted limit")
        self.account_number = account_number
        self.customer_id = customer_id
        self.account_type = account_type
        self.__balance = initial_balance

    def _lowest_stored_balance(self) -> int:
        return 0

    def check_balance(self) -> int:
        return self.__balance

    def _can_withdraw(self, amount: int) -> bool:
        return amount <= self.__balance

    def _ensure_can_withdraw(self, amount: int) -> None:
        validate_amount(amount)
        if not self._can_withdraw(amount):
            raise self.limit_error(self.limit_message)

    def deposit(self, amount: int) -> None:
        validate_amount(amount)
        self.__balance += amount

    def withdraw(self, amount: int) -> None:
        self._ensure_can_withdraw(amount)
        self.__balance -= amount

    def transfer(self, receiver: "BankAccount", amount: int) -> None:
        if not isinstance(receiver, BankAccount):
            raise InvalidTransferError("Invalid receiver account")
        if receiver.account_number == self.account_number:
            raise InvalidTransferError("Cannot transfer to the same account")
        self._ensure_can_withdraw(amount)
        self.__balance -= amount
        receiver.__balance += amount

    def display_account_details(self) -> None:
        print("Account Number:", self.account_number)
        print("Customer ID:", self.customer_id)
        print("Account Type:", self.account_type)
        print("Balance:", self.__balance)

    def to_dict(self) -> dict:
        return {
            "account_number": self.account_number,
            "customer_id": self.customer_id,
            "account_type": self.account_type,
            "balance": self.__balance,
        }


class SavingsAccount(BankAccount):
    limit_error = MinimumBalanceError
    limit_message = "Withdrawal would break the minimum balance"

    def __init__(
        self,
        account_number: int,
        customer_id: str,
        account_type: str,
        initial_balance: int,
        minimum_balance: int,
    ) -> None:
        super().__init__(
            account_number, customer_id, account_type, initial_balance
        )
        self.minimum_balance = minimum_balance

    def _can_withdraw(self, amount: int) -> bool:
        return self.check_balance() - amount >= self.minimum_balance

    def display_account_details(self) -> None:
        print("============= Savings Account =============")
        super().display_account_details()
        print("Minimum Balance:", self.minimum_balance)

    def to_dict(self) -> dict:
        return {**super().to_dict(), "minimum_balance": self.minimum_balance}


class CurrentAccount(BankAccount):
    limit_error = OverdraftLimitError
    limit_message = "Overdraft limit exceeded"

    def __init__(
        self,
        account_number: int,
        customer_id: str,
        account_type: str,
        initial_balance: int,
        overdraft_limit: int,
    ) -> None:
        # Set first: the parent constructor uses it to check the balance.
        self.overdraft_limit = overdraft_limit
        super().__init__(
            account_number, customer_id, account_type, initial_balance
        )

    def _lowest_stored_balance(self) -> int:
        return -self.overdraft_limit

    def _can_withdraw(self, amount: int) -> bool:
        return self.check_balance() - amount >= -self.overdraft_limit

    def display_account_details(self) -> None:
        print("============= Current Account =============")
        super().display_account_details()
        print("Overdraft Limit:", self.overdraft_limit)

    def to_dict(self) -> dict:
        return {**super().to_dict(), "overdraft_limit": self.overdraft_limit}


def account_from_dict(data: dict) -> BankAccount:
    """Rebuild the correct account subclass from a JSON record."""
    common = (
        data["account_number"],
        data["customer_id"],
        data["account_type"],
        data["balance"],
    )
    if data["account_type"] == "Savings":
        return SavingsAccount(*common, data["minimum_balance"])
    if data["account_type"] == "Current":
        return CurrentAccount(*common, data["overdraft_limit"])
    raise ValueError(f"Unknown account type: {data['account_type']}")