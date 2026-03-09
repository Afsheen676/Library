# Library Management System

## Course
Object Oriented Programming (OOP)

## Project Description
This project simulates a simple **Library Management System** using Python and **Object Oriented Programming principles**.  
It allows managing books, library members, borrowing and returning books, and calculating fines for late returns.  

The system separates **business logic** from the CLI, making it easy to test using unit tests.

---

## Features

- Add and manage books
- Register library members
- Borrow books (with availability check)
- Return books (with fine calculation)
- Maintain borrowing records
- List all books and members

---

## Business Rules

- A member can borrow at most **3 books**
- A book cannot be borrowed if it is unavailable
- A book must be returned by the same member who borrowed it
- Fine calculation starts **after 7 days**

---

## Fine Policy

- Implemented using **Strategy Pattern**
- `SimpleFinePolicy`: charges **5 units per late day**

---

## OOP Concepts Used

- **Encapsulation**: private variables like book availability and member borrowed books  
- **Polymorphism**: different behavior for borrowing/returning books per object  
- **Abstraction**: `FinePolicy` interface hides internal fine calculation  
- **Composition**: `Library` contains `Book`, `Member`, and `BorrowRecord` objects  

---

## Project Structure
Library-Management-System/
│
├── src/ # Business logic classes
│ └── library.py
├── tests/ # Unit tests
│ └── test_library.py
├── cli.py # Command-line interface menu
└── README.md # Project documentation 

---

## Running the CLI Program

Run the library menu interface:

```bash
python cli.py
Options in the menu:
1. Add Book
2. Add Member
3. Borrow Book
4. Return Book
5. List Books
6. List Members
7. Exit
Running Unit Tests
1. Unit tests cover:
2. Adding books and members
3. Borrowing and returning books
4. Borrow limits and availability
5. Fine calculation
6. Run all tests using:
Bash
python -m unittest discover
or run a specific test file:
Bash
python -m unittest tests/test_library.py
Design Notes
. Library Class: Main manager of books, members, and borrow records
. Book Class: Tracks book availability
. Member Class: Tracks borrowed books and limits
. BorrowRecord Class: Tracks borrow and return dates for fine calculation
. FinePolicy Interface: Allows different fine strategies (currently SimpleFinePolicy)

CLI: Handles user input/output only; all logic is separate in classes for easy testing

How Fines Are Calculated
1. Each borrowed book has a grace period of 7 days
2. SimpleFinePolicy charges 5 units per day after grace period
Example:
1. Borrowed on Jan 1, returned on Jan 20
2. Days borrowed = 19
3. Late days = 19 - 7 = 12
4. Fine = 12 × 5 = 60 units
