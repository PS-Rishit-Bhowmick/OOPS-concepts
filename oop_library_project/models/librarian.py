"""
librarian.py
Defines the Librarian class.

Demonstrates:
- Inheritance: Librarian extends Person, reusing name/id/email handling
  and only adding what's specific to librarians.
- Encapsulation: staff_number is private with read-only access.
"""

from models.person import Person


class Librarian(Person):
    """Staff member who manages the library."""

    def __init__(self, name: str, person_id: str, email: str, staff_number: str):
        super().__init__(name, person_id, email)
        self.__staff_number = staff_number

    def get_role(self) -> str:
        return "Librarian"

    @property
    def staff_number(self) -> str:
        return self.__staff_number
