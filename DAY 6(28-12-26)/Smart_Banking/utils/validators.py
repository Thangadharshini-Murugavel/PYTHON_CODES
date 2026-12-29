"""Custom exceptions and input validation."""

import re

EMAIL_PATTERN = re.compile(r"[^@\s]+@[^@\s.]+(\.[^@\s.]+)+")
PHONE_PATTERN = re.compile(r"[0-9]{10}")


class BankingError(Exception):
    """Base class for every expected banking failure."""


class InvalidAmountError(BankingError):
    pass


class InsufficientBalanceError(BankingError):
    pass


class MinimumBalanceError(InsufficientBalanceError):
    pass


class OverdraftLimitError(InsufficientBalanceError):
    pass


class AccountNotFoundError(BankingError):
    pass


class InvalidCustomerError(BankingError):
    pass


class InvalidTransferError(BankingError, ValueError):
    pass


class DataFileError(BankingError):
    pass


def validate_amount(amount: int) -> None:
    """Accept positive whole rupees only (bool is not an amount)."""
    if not isinstance(amount, int) or isinstance(amount, bool):
        raise InvalidAmountError("Amount must be a whole number")
    if amount <= 0:
        raise InvalidAmountError("Amount must be greater than zero")


def validate_name(name: str) -> None:
    if not isinstance(name, str) or not name.strip():
        raise InvalidCustomerError("Customer name cannot be empty")
    has_letter = any(char.isalpha() for char in name)
    if not has_letter or any(char.isdigit() for char in name):
        raise InvalidCustomerError("Name must have letters and no digits")


def validate_email(email: str) -> None:
    if not isinstance(email, str) or not EMAIL_PATTERN.fullmatch(email):
        raise InvalidCustomerError("Invalid email address")


def validate_phone(phone: str) -> None:
    if not isinstance(phone, str) or not PHONE_PATTERN.fullmatch(phone):
        raise InvalidCustomerError("Phone number must contain 10 digits")