class Book:
    def __init__(self,title,author,available):
        self.Title=title
        self.Author=author
        self.is_available = available
class Member:
    def __init__(self,name):
        self.name=name
        self.borrowed_books=[]
    def borrow_book(self,book_object):
        self.borrowed_books.append(book_object)
    def return_book(self, book_object):
        self.borrowed_books.remove(book_object)
class Library:
    def __init__(self):
        self.Books=[]
        self.Members=[]
    def add_book(self, new_book_object):
        self.Books.append(new_book_object)
    def register_member(self, new_member_object):
        self.Members.append(new_member_object)
    def lend_book(self, member_name, book_title):
        found_member = None
        for memeber in self.Members: 
            if memeber.name== member_name:
                found_member = memeber
                break
        found_book = None
        for book in self.Books:
            if book.Title == book_title:
                found_book = book
                break
        if found_member is None:
            print(f"Error: Member '{member_name}' not found.")
        elif found_book is None:
            print(f"Error: Book '{book_title}' not found in library.")
        elif not found_book.is_available:  
            print(f"Error: Book '{book_title}' is currently unavailable.")
        else:
            found_book.is_available = False
            found_member.borrow_book(found_book)
            print(f"Success: '{book_title}' was lent to {member_name}.")
    def show_available_books(self):
        for book in self.Books:
            if book.is_available == True:
                print(f"Title: {book.Title}\nAuthor:{book.Author}")
    def return_book(self, member_name, book_title):
        found_member = None
        for member in self.Members:
            if member.name == member_name:
                found_member = member
                break
        found_book = None
        for book in self.Books:
            if book.Title == book_title:
                found_book = book
                break
        if found_member is None:
            print(f"Error: Member '{member_name}' not found.")
        elif found_book is None:
            print(f"Error: Book '{book_title}' not found in library.")
        elif found_book not in found_member.borrowed_books:
            print(f"Error: {member_name} does not currently have '{book_title}'.")
        else:
            found_book.is_available = True
            found_member.return_book(found_book)
            print(f"Success: {member_name} returned '{book_title}'.")
# --- Phase 4: Library System Execution ---
print("--- 1. Initializing Library ---")
# 1. Create a library
my_library = Library()
# 2. Create books (assuming available=True)
book1 = Book("Harry Potter", "J.K. Rowling", True)
book2 = Book("1984", "George Orwell", True)
book3 = Book("The Lord of the Rings", "J.R.R. Tolkien", True)
# 3. Add books to the library
my_library.add_book(book1)
my_library.add_book(book2)
my_library.add_book(book3)
# 4. Register members
member1 = Member("Arya")
member2 = Member("Sara")
my_library.register_member(member1)
my_library.register_member(member2)
print("\n--- 2. Showing Available Books (Initial) ---")
my_library.show_available_books()
print("\n--- 3. Lending Operations ---")
# Arya borrows Harry Potter (Success)
my_library.lend_book("Arya", "Harry Potter")
# Sara tries to borrow a non-existent book (Error)
my_library.lend_book("Sara", "Atomic Habits")
# Arya tries to borrow Harry Potter again (Error - Unavailable)
my_library.lend_book("Arya", "Harry Potter")
# A non-existent member tries to borrow a book (Error)
my_library.lend_book("Nima", "1984")
print("\n--- 4. Showing Available Books (After Lending) ---")
my_library.show_available_books() # Harry Potter should be missing
print("\n--- 5. Return Operations ---")
# Arya returns Harry Potter (Success)
my_library.return_book("Arya", "Harry Potter")
# Sara tries to return a book she never borrowed (Error)
my_library.return_book("Sara", "Harry Potter")
print("\n--- 6. Showing Available Books (Final) ---")
my_library.show_available_books() # Harry Potter should be back