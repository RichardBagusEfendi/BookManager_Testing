import unittest
from book import Book
from book_manager import BookManager


class TestBookManagerPassed(unittest.TestCase):
    def setUp(self):
        self.book_manager = BookManager()

    # Test 1: Tambah buku
    def test_add_book(self):
        book = Book("Pemrograman", "Andi", 2020)
        self.book_manager.add_book(book)
        self.assertEqual(self.book_manager.get_book_count(), 1)

    # Test 2: Hapus buku yang ada
    def test_remove_existing_book(self):
        book = Book("Basis Data", "Citra", 2021)
        self.book_manager.add_book(book)
        removed = self.book_manager.remove_book("Basis Data")
        self.assertTrue(removed)
        self.assertEqual(self.book_manager.get_book_count(), 0)

    # Test 3: Ambil buku berdasarkan penulis
    def test_get_books_by_author(self):
        b1 = Book("Algoritma", "Andi", 2021)
        b2 = Book("Struktur Data", "Andi", 2022)
        self.book_manager.add_book(b1)
        self.book_manager.add_book(b2)
        books = self.book_manager.find_books_by_author("Andi")
        self.assertEqual(len(books), 2)

    # Test 4: Ambil semua buku
    def test_get_all_books(self):
        b1 = Book("AI", "Citra", 2022)
        b2 = Book("Machine Learning", "Citra", 2023)
        self.book_manager.add_book(b1)
        self.book_manager.add_book(b2)
        all_books = self.book_manager.get_all_books()
        self.assertEqual(len(all_books), 2)


if __name__ == "__main__":
    unittest.main()
