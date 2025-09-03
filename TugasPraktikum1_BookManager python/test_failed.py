import unittest

class TestBookManagerFail(unittest.TestCase):

    def test_invalid_book(self):
        """Testing menambahkan buku None, seharusnya ValueError, tapi tidak dilempar"""
        books = []
        books.append(None)
        self.assertRaises(ValueError, lambda: books[-1])

    def test_remove_nonexistent_book(self):
        """Testing menghapus buku yang tidak ada dalam list"""
        books = ["Book A", "Book B"]
        try:
            books.remove("Book C")
        except ValueError:
            pass 

        self.assertNotIn("Book C", books) 

if __name__ == "__main__":
    unittest.main()
