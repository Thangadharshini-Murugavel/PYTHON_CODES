"""Smart Banking System: interactive console menu."""

from datetime import datetime

from services.banking import BankingService
from utils.validators import BankingError, InvalidAmountError

MENU = """
========== SMART BANKING SYSTEM ==========

1. Register Customer
2. Create Bank Account
3. Deposit Money
4. Withdraw Money
5. Transfer Money
6. Check Balance
7. Search Customer
8. Display Customer Details
9. Display Account Details
10. Transaction History
11. Monthly Transaction Report
12. Exit
"""


def read_int(prompt: str) -> int:
    try:
        return int(input(prompt).strip())
    except ValueError:
        raise InvalidAmountError("Please enter a whole number") from None


def register_customer(bank: BankingService) -> None:
    customer = bank.register_customer(
        input("Name: "), input("Email: "), input("Phone: ")
    )
    print("Registered. Customer ID:", customer.customer_id)


def create_account(bank: BankingService) -> None:
    customer_id = input("Customer ID: ")
    bank.get_customer(customer_id)  # fail early for an unknown ID
    account_type = input("Account type (savings/current): ")
    balance = read_int("Opening balance: ")
    account = bank.create_account(customer_id, account_type, balance)
    print("Account created. Account number:", account.account_number)


def deposit_money(bank: BankingService) -> None:
    number = read_int("Account number: ")
    record = bank.deposit(number, read_int("Amount: "))
    print("Deposit successful.", record.transaction_id)
    print("Balance:", bank.check_balance(number))


def withdraw_money(bank: BankingService) -> None:
    number = read_int("Account number: ")
    record = bank.withdraw(number, read_int("Amount: "))
    print("Withdrawal successful.", record.transaction_id)
    print("Balance:", bank.check_balance(number))


def transfer_money(bank: BankingService) -> None:
    sender = read_int("From account: ")
    receiver = read_int("To account: ")
    record = bank.transfer(sender, receiver, read_int("Amount: "))
    print("Transfer successful.", record.transaction_id)
    print("Sender balance:", bank.check_balance(sender))


def check_balance(bank: BankingService) -> None:
    print("Balance:", bank.check_balance(read_int("Account number: ")))


def search_customer(bank: BankingService) -> None:
    matches = bank.search_customers(input("Customer ID, name or phone: "))
    if not matches:
        print("No matching customers.")
    for customer in matches:
        print(f"{customer.customer_id} | {customer.name} | {customer.phone}")


def show_customer(bank: BankingService) -> None:
    customer = bank.get_customer(input("Customer ID: "))
    customer.display_details()
    accounts = bank.get_customer_accounts(customer.customer_id)
    if not accounts:
        print("No accounts yet.")
    for account in accounts:
        print(f"  {account.account_number} ({account.account_type}): "
              f"{account.check_balance()}")


def show_account(bank: BankingService) -> None:
    number = read_int("Account number: ")
    bank.get_account(number).display_account_details()


def show_history(bank: BankingService) -> None:
    records = bank.get_history(read_int("Account number: "))
    if not records:
        print("No transactions found.")
    for record in records:
        record.display_transaction()


def show_monthly_report(bank: BankingService) -> None:
    text = input("Month (YYYY-MM): ").strip()
    try:
        period = datetime.strptime(text, "%Y-%m")
    except ValueError:
        raise InvalidAmountError("Use the format YYYY-MM") from None
    text = input("Account number (blank for all): ").strip()
    if text and not text.isdecimal():
        raise InvalidAmountError("Account number must be digits")
    number = int(text) if text else None

    report = bank.get_monthly_report(period.year, period.month, number)
    if not report["transactions"]:
        print("No transactions in this month.")
        return
    for record in report["transactions"]:
        record.display_transaction()
    print("Count:", len(report["transactions"]))
    for kind, total in report["totals"].items():
        print(f"Total {kind}: {total}")
    if number is not None:
        print("Money in:", report["money_in"])
        print("Money out:", report["money_out"])


ACTIONS = {
    "1": register_customer,
    "2": create_account,
    "3": deposit_money,
    "4": withdraw_money,
    "5": transfer_money,
    "6": check_balance,
    "7": search_customer,
    "8": show_customer,
    "9": show_account,
    "10": show_history,
    "11": show_monthly_report,
}


def main() -> None:
    try:
        bank = BankingService()
        while True:
            print(MENU)
            choice = input("Choose an option: ").strip()
            if choice == "12":
                break
            action = ACTIONS.get(choice)
            if action is None:
                print("Invalid choice. Enter a number from 1 to 12.")
                continue
            try:
                action(bank)
            except (BankingError, OSError) as error:
                print("Error:", error)
    except (KeyboardInterrupt, EOFError):
        print()
    print("Thank you for using Smart Banking.")


if __name__ == "__main__":
    main()