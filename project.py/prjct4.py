
# ── BOOK CLASS ─────────────────────────────────────────────────
#tODO: Define a class called Book
#class Book:

    #DO: Define __init__(self, title, author)
    #   Set up three attributes:
    #     self.title   = title
    #     self.author  = author
    #     self.is_borrowed = False   ← starts as not borrowed
    #def __init__(self, title, author):
        #pass  # replace pass with your attribute assignments

    #tODO: Define borrow(self)
    #   If self.is_borrowed is already True → print that it's already borrowed
    #   Otherwise → set self.is_borrowed = True and print a borrow message
    #def borrow(self):
        #pass

    #TODo: Define return_book(self)
    #   If self.is_borrowed is False → print that it wasn't borrowed
    #   Otherwise → set self.is_borrowed = False and print a return message
    #def return_book(self):
        #pass

    #TODo: Define __str__(self)
    #   Return a string like:  "Title by Author [Available]"
    #   or                     "Title by Author [Borrowed]"
    #def __str__(self):
        #pass


# ── LIBRARY ────────────────────────────────────────────────────
# TODo: Create at least 3 Book objects with different titles and authors
# Example: book1 = Book("Python Crash Course", "Eric Matthes")

#print("=" * 42)
#print("         📚  LIBRARY SYSTEM")
#print("=" * 42)

#tODO: Print each book (uses __str__ automatically)

# TODo: Borrow some books using .borrow()
# TODo: Try to borrow the same book twice to test the guard message

# TODo: Return a book using .return_book()
# TODo: Try to return a book that was never borrowed to test that guard

# TODo: Print each book again to show updated status

class Book:

    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_borrowed = False

    def borrow(self):
        if self.is_borrowed == True:
            print(f'"{self.title}" is already borrowed!')
        else:
            self.is_borrowed = True
            print(f'You borrowed "{self.title}".')

    def return_book(self):
        if self.is_borrowed == False:
            print(f'"{self.title}" was not borrowed!')
        else:
            self.is_borrowed = False
            print(f'You returned "{self.title}".')

    def __str__(self):
        if self.is_borrowed == True:
            status = "Borrowed"
        else:
            status = "Available"

        return f"{self.title} by {self.author} [{status}]"

book1 = Book("Coding", "Codingal")
book2 = Book("Harry Potter", "J.K. Rowling")
book3 = Book("Urooj Life", "Urooj")
print("=" * 42)
print("LIBRARY SYSTEM")
print("=" * 42)
print("\n--- All Books ---")
print(book1)
print(book2)
print(book3)
print("\n--- Borrowing Books ---")
book1.borrow()
book2.borrow()
book1.borrow()
print("\n--- Returning Books ---")
book1.return_book()
book3.return_book()
print("\n--- Updated Book List ---")
print(book1)
print(book2)
print(book3)
