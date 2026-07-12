"""
book.py
Defines the Book class.

Demonstrates:
- Encapsulation: all fields are private; the only way to change
  availability is through borrow_copy() / return_copy(), which enforce
  the business rule that copies can never go negative or above the total.
"""


class Book:
    """Represents a single title in the library catalog."""

    def __init__(self, title: str, author: str, isbn: str, total_copies: int = 1):
        self.__title = title
        self.__author = author
        self.__isbn = isbn
        self.__total_copies = total_copies
        self.__available_copies = total_copies

    @property
    def title(self) -> str:
        return self.__title

    @property
    def author(self) -> str:
        return self.__author

    @property
    def isbn(self) -> str:
        return self.__isbn

    @property
    def available_copies(self) -> int:
        return self.__available_copies

    def is_available(self) -> bool:
        return self.__available_copies > 0

    def borrow_copy(self):
        if not self.is_available():
            raise ValueError(f"No copies of '{self.__title}' are available")
        self.__available_copies -= 1

    def return_copy(self):
        if self.__available_copies < self.__total_copies:
            self.__available_copies += 1

    def __str__(self):
        return f"'{self.__title}' by {self.__author} ({self.__available_copies}/{self.__total_copies} available)"
