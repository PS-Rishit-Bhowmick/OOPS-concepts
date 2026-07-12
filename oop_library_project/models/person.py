"""
person.py
Defines the abstract base class Person.

Demonstrates:
- Abstraction: Person cannot be instantiated directly; subclasses must
  implement get_role().
- Encapsulation: name/id are protected, email is private and only
  reachable through a controlled property (with validation on write).
"""

from abc import ABC, abstractmethod


class Person(ABC):
    """Abstract base class representing anyone in the library system."""

    def __init__(self, name: str, person_id: str, email: str):
        self._name = name              # protected attribute
        self._person_id = person_id    # protected attribute
        self.__email = email           # private attribute (name-mangled)

    # ---- Encapsulated read-only access to protected fields ----
    @property
    def name(self) -> str:
        return self._name

    @property
    def person_id(self) -> str:
        return self._person_id

    # ---- Encapsulated access to the private field, with validation ----
    @property
    def email(self) -> str:
        return self.__email

    @email.setter
    def email(self, new_email: str):
        if "@" not in new_email:
            raise ValueError("Invalid email address")
        self.__email = new_email

    @abstractmethod
    def get_role(self) -> str:
        """Must be implemented by every subclass. This is the
        abstraction: Library code can call get_role() on any Person
        without knowing (or caring) which concrete subclass it is."""
        raise NotImplementedError

    def get_details(self) -> str:
        return f"{self.get_role()}: {self._name} (ID: {self._person_id})"
