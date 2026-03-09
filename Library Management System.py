#Project: Library Management System
#Course: Object Oriented Programming
#Description:
    #This project simulates a simple library management system using Object Oriented Programming principles.
#Features:
    #Add and manage books.
    #Register library members.
    #Borrow and return books.
    #Maintain borrow records.
    #Calculate late return fine.
    #Search books by title.
#OOP Concepts:
    #Encapsulation(private variables)
    #Polymorphism(one object can behave different for different objects)
    #Abstraction(hiding internal details)
    #Composition(one class can contain another class)
#Business Rules:
    #A member can borrow at most 3 books. 
    #book cannot borrow if unavailable.
    #book return by the same user who borrowed it.
    #fine strts aftr 7 days.
#FinePolicy:
    #SimpleFinePolicy charges 5 units per late day.
#system separates business logics from CLI, so it can be easily tested using unit tests.
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Set
from abc import ABC, abstractmethod
from datetime import date

# ---------- Policy Abstraction ----------
class FinePolicy(ABC):
    @abstractmethod
    def calculate(self, days_late: int) -> float:
        pass

class SimpleFinePolicy(FinePolicy):
    def __init__(self, per_day: float = 5.0):
        self.per_day = per_day
    def calculate(self, days_late: int) -> float:
        if days_late <= 0:
            return 0.0
        return days_late * self.per_day

# ---------- Data Models ----------
@dataclass
class Book:
    book_id: str
    title: str
    author: str
    _available: bool = field(default=True, repr=False)

    def borrow(self) -> None:
        if not self._available:
            raise ValueError("Book is not available.")
        self._available = False

    def return_book(self) -> None:
        self._available = True

    def is_available(self) -> bool:
        return self._available

@dataclass
class Member:
    member_id: str
    name: str
    _borrowed_books: Set[str] = field(default_factory=set, repr=False)

    def borrow_book(self, book_id: str, limits: int = 3) -> None:
        if len(self._borrowed_books) >= limits:
            raise ValueError("Borrow limit reached.")
        self._borrowed_books.add(book_id)

    def return_book(self, book_id: str) -> None:
        if book_id not in self._borrowed_books:
            raise ValueError("Book not borrowed by this member.")
        self._borrowed_books.remove(book_id)

    @property
    def borrowed_books(self) -> Set[str]:
        return set(self._borrowed_books)

@dataclass
class BorrowRecord:
    member_id: str
    book_id: str
    borrow_date: date
    return_date: Optional[date] = None

# ----------- Main Business Class ----------
class Library:
    def __init__(self, fine_policy: FinePolicy):
        self.fine_policy = fine_policy
        self.books: Dict[str, Book] = {}
        self.members: Dict[str, Member] = {}
        self.records: List[BorrowRecord] = []

    def add_book(self, book_id: str, title: str, author: str) -> None:
        if book_id in self.books:
            raise ValueError("Book ID already exists.")
        self.books[book_id] = Book(book_id, title, author)

    def add_member(self, member_id: str, name: str) -> None:
        if member_id in self.members:
            raise ValueError("Member ID already exists.")
        self.members[member_id] = Member(member_id, name)

    def borrow_book(self, member_id: str, book_id: str, borrow_date: date) -> None:
        if member_id not in self.members:
            raise KeyError("Member not found.")
        if book_id not in self.books:
            raise KeyError("Book not found.")
        member = self.members[member_id]
        book = self.books[book_id]
        book.borrow()
        member.borrow_book(book_id)
        record = BorrowRecord(member_id, book_id, borrow_date)
        self.records.append(record)

    def return_book(self, member_id: str, book_id: str, return_date: date) -> float:
        if member_id not in self.members:
            raise KeyError("Member not found.")
        if book_id not in self.books:
            raise KeyError("Book not found.")
        member = self.members[member_id]
        book = self.books[book_id]
        member.return_book(book_id)
        book.return_book()
        record = None
        for r in self.records:
            if r.book_id == book_id and r.member_id == member_id and r.return_date is None:
                record = r
                break
        if record is None:
            raise ValueError("Borrow record not found.")
        record.return_date = return_date
        days_borrowed = (return_date - record.borrow_date).days
        grace_period = 7
        days_late = max(0, days_borrowed - grace_period)
        fine = self.fine_policy.calculate(days_late)
        return fine

    # ---------- NEW METHOD: Search Book by Title ----------
    def search_book(self, title: str) -> List[Book]:
        results = []
        for book in self.books.values():
            if title.lower() in book.title.lower():
                results.append(book)
        return results

# ---------- CLI Menu ----------
def main():
    library = Library(SimpleFinePolicy())
    while True:
        print("\n===== Library Menu =====")
        print("1. Add Book.")
        print("2. Add Member.")
        print("3. Borrow Book.")
        print("4. Return Book.")
        print("5. List Books.")
        print("6. List Members.")
        print("7. Search Book by Title.")
        print("8. Exit.")
        choice = input("Enter choice: ")
        try:
            if choice == "1":
                book_id = input("Book ID: ")
                title = input("Title: ")
                author = input("Author: ")
                library.add_book(book_id, title, author)
                print("Book added successfully.")
            elif choice == "2":
                member_id = input("Member ID: ")
                name = input("Name: ")
                library.add_member(member_id, name)
                print("Member added successfully.")
            elif choice == "3":
                member_id = input("Member ID: ")
                book_id = input("Book ID: ")
                library.borrow_book(member_id, book_id, date.today())
                print("Book borrowed.")
            elif choice == "4":
                member_id = input("Member ID: ")
                book_id = input("Book ID: ")
                fine = library.return_book(member_id, book_id, date.today())
                print("Book returned.")
                print("Fine:", fine)
            elif choice == "5":
                if not library.books:
                    print("No books available.")
                else:
                    for book in library.books.values():
                        status = "Available" if book.is_available() else "Borrowed"
                        print(f"[{book.book_id}] {book.title} by {book.author} - {status}")
            elif choice == "6":
                if not library.members:
                    print("No members registered.")
                else:
                    for member in library.members.values():
                        print(f"[{member.member_id}] {member.name} - Borrowed: {member.borrowed_books}")
            elif choice == "7":
                title = input("Enter title to search: ")
                results = library.search_book(title)
                if results:
                    for book in results:
                        status = "Available" if book.is_available() else "Borrowed"
                        print(f"[{book.book_id}] {book.title} by {book.author} - {status}")
                else:
                    print("No books found.")
            elif choice == "8":
                print("Goodbye.")
                break
            else:
                print("Invalid choice.")
        except Exception as e:
            print("Error:", e)

if __name__ == "__main__":
    main()

# ---------- Unit Tests ----------
import unittest

class TestLibrary(unittest.TestCase):
    def setUp(self):
        self.library = Library(SimpleFinePolicy())
        self.library.add_book("B1", "Python", "John")
        self.library.add_book("B2", "AI", "Mike")
        self.library.add_member("M1", "Ali")
        self.library.add_member("M2", "Azan")
        self.library.add_member("M3", "Alia")

    def test_add_book_duplicate(self):
        with self.assertRaises(ValueError):
            self.library.add_book("B1", "New", "Author")

    def test_add_member_duplicate(self):
        with self.assertRaises(ValueError):
            self.library.add_member("M1", "Ahmed")

    def test_borrow_book(self):
        self.library.borrow_book("M1", "B1", date(2024, 1, 1))
        book = self.library.books["B1"]
        self.assertFalse(book.is_available())

    def test_borrow_unavailable_book(self):
        self.library.borrow_book("M1", "B1", date(2024, 1, 1))
        with self.assertRaises(ValueError):
            self.library.borrow_book("M2", "B1", date(2024, 1, 2))

    def test_borrow_limit(self):
        self.library.add_book("B3", "ML", "A")
        self.library.add_book("B4", "DL", "B")
        self.library.add_book("B5", "DS", "C")
        self.library.borrow_book("M1", "B1", date(2024, 1, 1))
        self.library.borrow_book("M1", "B2", date(2024, 1, 1))
        self.library.borrow_book("M1", "B3", date(2024, 1, 1))
        with self.assertRaises(ValueError):
            self.library.borrow_book("M1", "B4", date(2024, 1, 1))

    def test_return_book(self):
        self.library.borrow_book("M1", "B1", date(2024, 1, 1))
        fine = self.library.return_book("M1", "B1", date(2024, 1, 5))
        self.assertEqual(fine, 0)

    def test_return_not_borrowed(self):
        with self.assertRaises((ValueError, KeyError)):
            self.library.return_book("M1", "B1", date(2024, 1, 5))

    def test_fine_calculation(self):
        self.library.borrow_book("M1", "B1", date(2024, 1, 1))
        fine = self.library.return_book("M1", "B1", date(2024, 1, 20))
        self.assertTrue(fine > 0)

    # ---------- NEW TEST: Search Book ----------
    def test_search_book_found(self):
        results = self.library.search_book("python")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].book_id, "B1")

    def test_search_book_not_found(self):
        results = self.library.search_book("xyz")
        self.assertEqual(len(results), 0)

if __name__ == "__main__":
    unittest.main()