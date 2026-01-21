# tests/test_library.py
import unittest
from src.library import Library

class TestLibrarySprint1(unittest.TestCase):

    def setUp(self):
        self.lib = Library()

    def test_successful_book_addition(self):
        self.lib.add_book("B1", "1984", "George Orwell")
        self.assertIn("B1", self.lib.books)

    def test_duplicate_book_addition_raises_error(self):
        self.lib.add_book("B1", "1984", "George Orwell")
        with self.assertRaises(ValueError):
            self.lib.add_book("B1", "Animal Farm", "George Orwell")

if __name__ == "__main__":
    unittest.main()
class TestLibrarySprint2(unittest.TestCase):

    def setUp(self):
        self.lib = Library()
        self.lib.add_book("B1", "1984", "George Orwell")

    def test_borrow_available_book(self):
        self.lib.borrow_book("B1")
        self.assertEqual(self.lib.books["B1"]["status"], "Borrowed")

    def test_borrow_unavailable_book_raises_error(self):
        self.lib.borrow_book("B1")
        with self.assertRaises(ValueError):
            self.lib.borrow_book("B1")

    def test_return_book_updates_status(self):
        self.lib.borrow_book("B1")
        self.lib.return_book("B1")
        self.assertEqual(self.lib.books["B1"]["status"], "Available")
class TestLibrarySprint3(unittest.TestCase):

    def setUp(self):
        self.lib = Library()
        self.lib.add_book("B1", "1984", "George Orwell")

    def test_report_contains_header(self):
        report = self.lib.generate_report()
        self.assertIn("Book ID | Title | Author | Status", report)

    def test_report_contains_at_least_one_entry(self):
        report = self.lib.generate_report()
        self.assertIn("B1 | 1984 | George Orwell | Available", report)
