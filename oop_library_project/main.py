"""
main.py
Demo entry point. Run this file to see the whole system in action:

    python main.py
"""

from models.book import Book
from models.member import RegularMember, PremiumMember
from models.librarian import Librarian
from library import Library
from utils import validate_isbn


def main():
    lib = Library("City Central Library")

    # --- Functions (standalone) ---
    print("Is '9781234567890' a valid ISBN?", validate_isbn("9781234567890"))
    print()

    # --- Classes & Objects ---
    book1 = Book("Clean Code", "Robert C. Martin", "9781234567890", total_copies=2)
    book2 = Book("The Pragmatic Programmer", "Andrew Hunt", "9789876543210", total_copies=1)
    lib.add_book(book1)
    lib.add_book(book2)
    print()

    # --- Inheritance: RegularMember & PremiumMember both extend Member/Person ---
    alice = RegularMember("Alice", "M001", "alice@example.com")
    bob = PremiumMember("Bob", "M002", "bob@example.com")
    lib.register_member(alice)
    lib.register_member(bob)

    carol = Librarian("Carol", "L001", "carol@example.com", staff_number="S100")
    print(carol.get_details())
    print()

    # --- Encapsulation: issuing goes through Library's controlled methods ---
    lib.issue_book(book1.isbn, alice.person_id)
    lib.issue_book(book1.isbn, bob.person_id)
    lib.issue_book(book2.isbn, alice.person_id)
    print()

    print("Available books right now:")
    for line in lib.list_available_books():
        print(" -", line)
    print()

    # --- Polymorphism: same method call, different fine calculation ---
    lib.return_book(book1.isbn, alice.person_id, days_overdue=3)  # Regular: Rs.5/day
    lib.return_book(book1.isbn, bob.person_id, days_overdue=3)    # Premium: Rs.2/day


if __name__ == "__main__":
    main()
