"""
utils.py
Plain standalone functions (not tied to any class) used by the project.
"""


def validate_isbn(isbn: str) -> bool:
    """Very simple ISBN sanity check: digits only, length 10 or 13."""
    return isbn.isdigit() and len(isbn) in (10, 13)


def format_currency(amount: float) -> str:
    """Formats a number as a currency string, e.g. 12.5 -> 'Rs. 12.50'."""
    return f"Rs. {amount:.2f}"
