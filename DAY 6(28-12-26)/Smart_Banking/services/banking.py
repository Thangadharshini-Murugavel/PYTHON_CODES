"""Banking operations and JSON persistence."""

import json
import os
from typing import Any

from models.account import (
    BankAccount,
    CurrentAccount,
    SavingsAccount,
    account_from_dict,
)
from models.customer import Customer
from services.transactions import (
    DEPOSIT,
    TRANSFER,
    WITHDRAWAL,
    Transaction,
    monthly_report,
    transaction_history,
)
from utils.decorators import transaction_logger
from utils.validators import (
    AccountNotFoundError,
    DataFileError,
    InvalidAmountError,
    InvalidCustomerError,
    InvalidTransferError,
    validate_email,
    validate_name,
    validate_phone,
)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")


class BankingService:

    def __init__(self, data_dir: str = DATA_DIR) -> None:
        os.makedirs(data_dir, exist_ok=True)
        self.customers_file = os.path.join(data_dir, "customers.json")
        self.accounts_file = os.path.join(data_dir, "accounts.json")
        self.transactions_file = os.path.join(data_dir, "transactions.json")
        self.counters_file = os.path.join(data_dir, "counters.json")

    # ---------------- file handling ----------------

    def load_data(self, file_path: str, default: Any = None) -> Any:
        """Read JSON; a missing or empty file gives the default ([])."""
        default = [] if default is None else default
        try:
            with open(file_path, "r", encoding="utf-8") as file:
                content = file.read().strip()
            data = json.loads(content) if content else default
        except FileNotFoundError:
            return default
        except (OSError, ValueError) as error:
            raise DataFileError(f"Cannot read {file_path}: {error}") from error
        if not isinstance(data, type(default)):
            raise DataFileError(f"Unexpected data format in {file_path}")
        return data

    def save_data(self, file_path: str, data: Any) -> None:
        self._commit({file_path: data})

    def _commit(self, changes: dict[str, Any]) -> None:
        """Save several files together; restore them all if any write fails."""
        originals: dict[str, bytes | None] = {}
        replaced: list[str] = []
        try:
            for path, data in changes.items():
                originals[path] = None
                if os.path.exists(path):
                    with open(path, "rb") as file:
                        originals[path] = file.read()
                with open(path + ".tmp", "w", encoding="utf-8") as file:
                    json.dump(data, file, indent=4)
            for path in changes:
                os.replace(path + ".tmp", path)
                replaced.append(path)
        except BaseException as error:
            for path in replaced:
                self._restore(path, originals[path])
            if isinstance(error, OSError):
                raise DataFileError(f"Could not save: {error}") from error
            raise
        finally:
            for path in changes:
                if os.path.exists(path + ".tmp"):
                    os.remove(path + ".tmp")

    @staticmethod
    def _restore(path: str, content: bytes | None) -> None:
        if content is None:
            os.remove(path)
        else:
            with open(path, "wb") as file:
                file.write(content)

    # ---------------- ID generation ----------------

    def _counters(self) -> dict[str, int]:
        return self.load_data(self.counters_file, default={})

    def _next_customer_number(self) -> int:
        records = self.load_data(self.customers_file)
        records += self.load_data(self.accounts_file)
        used = [int(r["customer_id"].removeprefix("CUST")) for r in records]
        return max([self._counters().get("customer", 0), *used]) + 1

    def generate_customer_id(self) -> str:
        return f"CUST{self._next_customer_number():04d}"

    def generate_account_number(self) -> int:
        used = [
            a["account_number"] for a in self.load_data(self.accounts_file)
        ]
        used += [t.account_number for t in self._transactions()]
        last = self._counters().get("account", 100000)
        return max([last, *used]) + 1

    def _next_transaction_number(self) -> int:
        used = [
            int(t.transaction_id.removeprefix("TXN"))
            for t in self._transactions()
        ]
        return max([self._counters().get("transaction", 0), *used]) + 1

    def _new_transaction(
        self,
        account_number: int,
        kind: str,
        amount: int,
        receiver: int | None = None,
    ) -> tuple[Transaction, dict[str, Any]]:
        """Build a record and the file changes needed to store it."""
        number = self._next_transaction_number()
        record = Transaction(
            f"TXN{number:06d}", account_number, kind, amount, receiver
        )
        history = self.load_data(self.transactions_file)
        history.append(record.to_dict())
        counters = {**self._counters(), "transaction": number}
        return record, {
            self.transactions_file: history,
            self.counters_file: counters,
        }

    # ---------------- customers ----------------

    def get_customers(self) -> list[Customer]:
        try:
            return [
                Customer.from_dict(item)
                for item in self.load_data(self.customers_file)
            ]
        except (KeyError, TypeError) as error:
            raise DataFileError(f"Bad customer record: {error}") from error

    def get_customer(self, customer_id: str) -> Customer:
        wanted = customer_id.strip().upper()
        for customer in self.get_customers():
            if customer.customer_id == wanted:
                return customer
        raise InvalidCustomerError("Customer not found")

    def search_customers(self, query: str) -> list[Customer]:
        """Match an exact ID or phone, or any part of a name."""
        text = query.strip().casefold()
        if not text:
            return []
        return [
            c
            for c in self.get_customers()
            if text in (c.customer_id.casefold(), c.phone)
            or text in c.name.casefold()
        ]

    def register_customer(
        self, name: str, email: str, phone: str
    ) -> Customer:
        name, phone = name.strip(), phone.strip()
        email = email.strip().lower()
        validate_name(name)
        validate_email(email)
        validate_phone(phone)

        if any(c.email.casefold() == email for c in self.get_customers()):
            raise InvalidCustomerError("Email already registered")

        number = self._next_customer_number()
        customer = Customer(f"CUST{number:04d}", name, email, phone)
        customers = self.load_data(self.customers_file)
        customers.append(customer.to_dict())
        self._commit({
            self.customers_file: customers,
            self.counters_file: {**self._counters(), "customer": number},
        })
        return customer

    # ---------------- accounts ----------------

    def create_account(
        self,
        customer_id: str,
        account_type: str,
        initial_balance: int,
        minimum_balance: int = 1000,
        overdraft_limit: int = 5000,
    ) -> BankAccount:
        customer_id = self.get_customer(customer_id).customer_id

        if (not isinstance(initial_balance, int)
                or isinstance(initial_balance, bool)):
            raise InvalidAmountError("Initial balance must be a whole number")
        if initial_balance < 0:
            raise InvalidAmountError("Initial balance cannot be negative")

        kind = account_type.strip().lower()
        number = self.generate_account_number()

        if kind == "savings":
            if initial_balance < minimum_balance:
                raise InvalidAmountError(
                    "Savings account requires minimum balance of "
                    f"{minimum_balance}"
                )
            account: BankAccount = SavingsAccount(
                number, customer_id, "Savings",
                initial_balance, minimum_balance,
            )
        elif kind == "current":
            account = CurrentAccount(
                number, customer_id, "Current",
                initial_balance, overdraft_limit,
            )
        else:
            raise InvalidAmountError("Account type must be Savings or Current")

        changes: dict[str, Any] = {}
        if initial_balance > 0:  # the opening money is a deposit
            _, changes = self._new_transaction(
                number, DEPOSIT, initial_balance
            )
        accounts = self.load_data(self.accounts_file)
        accounts.append(account.to_dict())
        changes[self.accounts_file] = accounts
        changes[self.counters_file] = {
            **changes.get(self.counters_file, self._counters()),
            "account": number,
        }
        self._commit(changes)
        return account

    def get_accounts(self) -> list[BankAccount]:
        try:
            return [
                account_from_dict(item)
                for item in self.load_data(self.accounts_file)
            ]
        except (KeyError, TypeError, ValueError) as error:
            raise DataFileError(f"Bad account record: {error}") from error

    def get_account(self, account_number: int) -> BankAccount:
        for account in self.get_accounts():
            if account.account_number == account_number:
                return account
        raise AccountNotFoundError(f"Account {account_number} not found")

    def get_customer_accounts(self, customer_id: str) -> list[BankAccount]:
        return [
            a for a in self.get_accounts() if a.customer_id == customer_id
        ]

    def check_balance(self, account_number: int) -> int:
        return self.get_account(account_number).check_balance()

    # ---------------- money operations ----------------

    def _record(
        self,
        updated: list[BankAccount],
        kind: str,
        amount: int,
    ) -> Transaction:
        """Save new balances and exactly one transaction together."""
        balances = {a.account_number: a.check_balance() for a in updated}
        accounts = self.load_data(self.accounts_file)
        for data in accounts:
            if data["account_number"] in balances:
                data["balance"] = balances[data["account_number"]]

        receiver = updated[1].account_number if kind == TRANSFER else None
        record, changes = self._new_transaction(
            updated[0].account_number, kind, amount, receiver
        )
        changes[self.accounts_file] = accounts
        self._commit(changes)
        return record

    @transaction_logger
    def deposit(self, account_number: int, amount: int) -> Transaction:
        account = self.get_account(account_number)
        account.deposit(amount)
        return self._record([account], DEPOSIT, amount)

    @transaction_logger
    def withdraw(self, account_number: int, amount: int) -> Transaction:
        account = self.get_account(account_number)
        account.withdraw(amount)
        return self._record([account], WITHDRAWAL, amount)

    @transaction_logger
    def transfer(
        self,
        sender_account_number: int,
        receiver_account_number: int,
        amount: int,
    ) -> Transaction:
        if sender_account_number == receiver_account_number:
            raise InvalidTransferError("Cannot transfer to the same account")
        sender = self.get_account(sender_account_number)
        receiver = self.get_account(receiver_account_number)
        sender.transfer(receiver, amount)
        return self._record([sender, receiver], TRANSFER, amount)

    # ---------------- history and reports ----------------

    def _transactions(self) -> list[Transaction]:
        try:
            return [
                Transaction.from_dict(item)
                for item in self.load_data(self.transactions_file)
            ]
        except (KeyError, TypeError, ValueError) as error:
            raise DataFileError(f"Bad transaction record: {error}") from error

    def get_history(self, account_number: int) -> list[Transaction]:
        self.get_account(account_number)
        return list(transaction_history(self._transactions(), account_number))

    def get_monthly_report(
        self, year: int, month: int, account_number: int | None = None
    ) -> dict:
        if account_number is not None:
            self.get_account(account_number)
        return monthly_report(
            self._transactions(), year, month, account_number
        )