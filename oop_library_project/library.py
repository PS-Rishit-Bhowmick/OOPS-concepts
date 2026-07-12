"""
library.py
Defines the Library class, which coordinates Books and Members.

Demonstrates:
- Encapsulation: the catalog and member registry are private dicts;
  outside code can only interact with them through Library's methods.
- Polymorphism in action: issue_book/return_book call member.calculate_fine()
  without knowing (or needing to know) whether the member is a
  RegularMember or PremiumMember -- the correct version runs automatically.
"""

from models.book import Book
from models.member import Member
from utils import format_currency


class Library:
    """Central class that ties books and members together."""

    def __init__(self, name: str):
        self.__name = name
        self.__catalog = {}   # isbn -> Book
        self.__members = {}   # person_id -> Member

    @property
    def name(self) -> str:
        return self.__name

    def add_book(self, book: Book):
        self.__catalog[book.isbn] = book
        print(f"Added: {book}")

    def register_member(self, member: Member):
        self.__members[member.person_id] = member
        print(f"Registered {member.get_details()}")

    def issue_book(self, isbn: str, person_id: str):
        book = self.__catalog.get(isbn)
        member = self.__members.get(person_id)

        if not book or not member:
            print("Book or member not found.")
            return
        if not member.can_borrow():
            print(f"{member.name} has reached their borrowing limit.")
            return
        if not book.is_available():
            print(f"'{book.title}' is currently unavailable.")
            return

        book.borrow_copy()
        member.borrow(book)
        print(f"Issued '{book.title}' to {member.name}")

    def return_book(self, isbn: str, person_id: str, days_overdue: int = 0):
        book = self.__catalog.get(isbn)
        member = self.__members.get(person_id)

        if not book or not member:
            print("Book or member not found.")
            return

        book.return_copy()
        member.return_book(book)

        # Polymorphic call: behaviour depends on the member's actual class
        fine = member.calculate_fine(days_overdue)

        if fine > 0:
            print(f"'{book.title}' returned by {member.name}. Fine due: {format_currency(fine)}")
        else:
            print(f"'{book.title}' returned by {member.name} on time. No fine.")

    def list_available_books(self):
        return [str(b) for b in self.__catalog.values() if b.is_available()]
