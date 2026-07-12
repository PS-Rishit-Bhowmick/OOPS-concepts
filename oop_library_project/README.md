# 📚 Welcome to the Library Management System!

Hi there! 👋 Welcome to this small, self-contained Library Management System. 

I built this project to serve as a practical, hands-on demonstration of core Object-Oriented Programming (OOP) concepts in Python. Whether you're learning OOP for the first time or just brushing up on the basics, this codebase is designed to be easy to read and understand.

## 🚀 Getting Started

Want to see it in action? It's super simple. There are absolutely **zero external dependencies** — it runs purely on the standard Python 3 library.

Just open your terminal and run:

```bash
python3 main.py
```

## 📁 What's Inside? (Project Structure)

Here's a quick tour of how the code is organized:

```text
oop_library_project/
├── main.py              # 🎬 The main act! Run this file to see the demo.
├── library.py           # 🏛️ The Library class (the brain coordinating books & members).
├── utils.py             # 🛠️ Handy standalone helper functions.
├── models/              # 📦 Where all our core entities live:
│   ├── person.py        # 👤 The Abstract base class for any person.
│   ├── member.py        # 💳 Member types: Regular and Premium.
│   ├── librarian.py     # 🧑‍🏫 The Librarian class.
│   └── book.py          # 📖 The Book class.
└── README.md            # 📍 You are here!
```

## 🧠 The Cool Stuff: OOP in Action

This project isn't just about managing books; it's about showing how OOP principles come together to create clean, manageable code. Here’s where you can find these concepts at play:

| Concept | Where to find it |
|---|---|
| **Functions** | Look at `utils.validate_isbn()` and `utils.format_currency()`. These are plain functions not tied to any class. Plus, every method across our classes acts as a function! |
| **Classes & Objects** | `Book`, `Person`, `Member`, `Librarian`, and `Library` are our blueprints (classes). In `main.py`, we bring them to life by creating real objects (like `alice`, `book1`, `lib`). |
| **Encapsulation** | We keep our data safe! Classes hide their real state in private (e.g., `__field`) or protected (`_field`) attributes. You can only interact with them through specific methods. For example, `Book.__available_copies` can only be changed via `borrow_copy()` or `return_copy()`, which enforce our library rules (no negative copies allowed!). Also, `Person.email` is private and uses a setter to validate the format. |
| **Abstraction** | `Person` is an Abstract Base Class (`ABC`) with an abstract `get_role()` method. You can't just create a generic `Person` (try `Person(...)` and watch Python raise a `TypeError`!). The `Library` code simply calls `get_role()` or `get_details()` without needing to know exactly what kind of person it is. |
| **Inheritance** | Both `Member` and `Librarian` inherit from `Person`. Furthermore, `RegularMember` and `PremiumMember` inherit from `Member`, meaning they reuse all the borrowing logic and only override the parts that are unique to them. |
| **Polymorphism** | When `Library.return_book()` is called, it triggers `member.calculate_fine(days_overdue)` exactly the same way for any member. However, a `RegularMember` is charged ₹5/day, while a `PremiumMember` gets a discount at ₹2/day. The code automatically runs the correct version based on who the member actually is! |

## 🎬 Seeing it in Action

When you run `main.py`, the script simulates issuing the book "Clean Code" to both a regular member (Alice) and a premium member (Bob). It then simulates them returning the book 3 days late. 

Thanks to **polymorphism**, you'll notice the fine is different even though the exact same method was called:

```text
'Clean Code' returned by Alice. Fine due: Rs. 15.00
'Clean Code' returned by Bob. Fine due: Rs. 6.00
```

## 🌱 Where to Go From Here? (Next Steps)

If you'd like to take this project further, here are some fun ideas for extensions:

- 💾 **Data Persistence**: Save the books and members to a JSON or SQLite file so data isn't lost when the program closes.
- 🕒 **Reservations**: Add a `Reservation` class to let members place holds on books that are currently checked out.
- 🌐 **User Interface**: Build a Command Line Interface (CLI) or a simple web interface (using something like Flask or FastAPI) on top of the `Library` system.

---
*Happy coding!* 💻
