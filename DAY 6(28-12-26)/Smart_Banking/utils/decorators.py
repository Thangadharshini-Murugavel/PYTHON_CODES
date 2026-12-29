"""Reusable decorators."""

from functools import wraps
from typing import Any, Callable


def transaction_logger(func: Callable[..., Any]) -> Callable[..., Any]:
    """Log the start and outcome of a banking operation."""

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        print(f"[LOG] Starting {func.__name__}...")
        try:
            result = func(*args, **kwargs)
        except Exception:
            print(f"[LOG] {func.__name__} failed.")
            raise
        print(f"[LOG] {func.__name__} completed successfully.")
        return result

    return wrapper