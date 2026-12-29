"""Transaction model, history generator and monthly report."""

from datetime import datetime
from typing import Iterable, Iterator

DEPOSIT = "Deposit"
WITHDRAWAL = "Withdrawal"
TRANSFER = "Transfer"


class Transaction:
    def __init__(
        self,
        transaction_id: str,
        account_number: int,
        transaction_type: str,
        amount: int,
        receiver_account_number: int | None = None,
        date: datetime | None = None,
    ) -> None:
        self.transaction_id = transaction_id
        self.account_number = account_number
        self.transaction_type = transaction_type
        self.amount = amount
        self.receiver_account_number = receiver_account_number
        self.date = date or datetime.now()

    def involves(self, account_number: int) -> bool:
        return account_number in (
            self.account_number,
            self.receiver_account_number,
        )

    def display_transaction(self) -> None:
        print("Transaction ID:", self.transaction_id)
        print("Account Number:", self.account_number)
        print("Transaction Type:", self.transaction_type)
        if self.receiver_account_number is not None:
            print("Receiver Account:", self.receiver_account_number)
        print("Amount:", self.amount)
        print("Date:", self.date.strftime("%Y-%m-%d %H:%M:%S"))
        print("--------------------------------")

    def to_dict(self) -> dict:
        return {
            "transaction_id": self.transaction_id,
            "account_number": self.account_number,
            "transaction_type": self.transaction_type,
            "amount": self.amount,
            "receiver_account_number": self.receiver_account_number,
            "date": self.date.isoformat(timespec="seconds"),
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Transaction":
        return cls(
            data["transaction_id"],
            data["account_number"],
            data["transaction_type"],
            data["amount"],
            data.get("receiver_account_number"),
            datetime.fromisoformat(data["date"]),
        )


def transaction_history(
    transactions: Iterable[Transaction], account_number: int | None = None
) -> Iterator[Transaction]:
    """Lazily yield all transactions, or only those of one account."""
    for transaction in transactions:
        if account_number is None or transaction.involves(account_number):
            yield transaction


def monthly_report(
    transactions: Iterable[Transaction],
    year: int,
    month: int,
    account_number: int | None = None,
) -> dict:
    """Summarise one month, for the whole bank or a single account."""
    selected = [
        item
        for item in transaction_history(transactions, account_number)
        if (item.date.year, item.date.month) == (year, month)
    ]
    totals = {
        kind: sum(t.amount for t in selected if t.transaction_type == kind)
        for kind in (DEPOSIT, WITHDRAWAL, TRANSFER)
    }
    report = {"transactions": selected, "totals": totals}

    if account_number is not None:
        money_in = sum(
            t.amount
            for t in selected
            if t.transaction_type == DEPOSIT
            or t.receiver_account_number == account_number
        )
        money_out = sum(t.amount for t in selected) - money_in
        report.update(money_in=money_in, money_out=money_out)

    return report