"""
member.py
Defines Member (base) and two concrete subclasses: RegularMember and
PremiumMember.

Demonstrates:
- Inheritance: Member extends Person; RegularMember/PremiumMember extend
  Member.
- Polymorphism: calculate_fine() is called the same way on any Member,
  but each subclass computes it differently.
- Encapsulation: borrowed-books list and borrowing limit are protected
  and only modified through methods.
"""

from models.person import Person


class Member(Person):
    """Base member class. Provides shared borrowing behaviour."""

    def __init__(self, name: str, person_id: str, email: str, max_books: int = 3):
        super().__init__(name, person_id, email)
        self._borrowed_books = []
        self._max_books = max_books

    def get_role(self) -> str:
        return "Member"

    def can_borrow(self) -> bool:
        return len(self._borrowed_books) < self._max_books

    def borrow(self, book):
        self._borrowed_books.append(book)

    def return_book(self, book):
        if book in self._borrowed_books:
            self._borrowed_books.remove(book)

    def calculate_fine(self, days_overdue: int) -> float:
        """Default fine calculation. Overridden below (polymorphism)."""
        rate_per_day = 5.0
        return max(0, days_overdue) * rate_per_day


class RegularMember(Member):
    """Standard member: normal borrowing limit, standard fine rate."""

    def get_role(self) -> str:
        return "Regular Member"

    def calculate_fine(self, days_overdue: int) -> float:
        rate_per_day = 5.0
        return max(0, days_overdue) * rate_per_day


class PremiumMember(Member):
    """Premium member: higher borrowing limit, discounted fine rate."""

    def __init__(self, name: str, person_id: str, email: str):
        super().__init__(name, person_id, email, max_books=6)

    def get_role(self) -> str:
        return "Premium Member"

    def calculate_fine(self, days_overdue: int) -> float:
        rate_per_day = 2.0  # premium members get a discount
        return max(0, days_overdue) * rate_per_day
