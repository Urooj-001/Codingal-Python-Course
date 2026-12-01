#test-3 Library Book System

class Book:
    def __init__(self,title,author,is_borrowed):
        self.title = title
        self.author = author
        self.is_borrowed = False
    def borrow(self):
        if self.is_borrowed == False:
            self.is_borrowed = True
            print(self.title, "has been borrowed successfully!")
        else:
            print(self.title, "is already borrowed.")
    def return_book(self):
        if self.is_borrowed == True:
            self.is_borrowed= False
            print(self.title,"has been returned successfully!")
        else:
            print(self.title,"is already returned.")

book1 = Book("Harry Potter","J.K Rowling",True)
book2 = Book("Computer textbook","Codingal",False)
book3 = Book("Urooj Adventure","Urooj A.R",True)

book1.borrow()
book2.borrow()
book3.borrow()