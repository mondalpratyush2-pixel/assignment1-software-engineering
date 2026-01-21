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
