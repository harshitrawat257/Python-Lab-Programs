class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available = True

    def display(self):
        status = "Available" if self.available else "Lent"
        print(self.book_id, self.title, self.author, status)


class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []

    def borrow(self, book):
        self.borrowed_books.append(book.book_id)

    def return_book(self, book):
        if book.book_id in self.borrowed_books:
            self.borrowed_books.remove(book.book_id)


class Library:
    def __init__(self):
        self.books = {}
        self.members = {}

    def add_book(self):
        book_id = input()
        title = input()
        author = input()
        self.books[book_id] = Book(book_id, title, author)

    def add_member(self):
        member_id = input()
        name = input()
        self.members[member_id] = Member(member_id, name)

    def lend_book(self):
        book_id = input()
        member_id = input()
        if book_id in self.books and member_id in self.members:
            book = self.books[book_id]
            member = self.members[member_id]
            if book.available:
                book.available = False
                member.borrow(book)
                print("Book Lent")
            else:
                print("Book Not Available")
        else:
            print("Invalid Book or Member")

    def return_book(self):
        book_id = input()
        member_id = input()
        if book_id in self.books and member_id in self.members:
            book = self.books[book_id]
            member = self.members[member_id]
            book.available = True
            member.return_book(book)
            print("Book Returned")
        else:
            print("Invalid Book or Member")

    def display_books(self):
        for book in self.books.values():
            book.display()


library = Library()

while True:
    print("1 Add Book")
    print("2 Add Member")
    print("3 Lend Book")
    print("4 Return Book")
    print("5 Display Books")
    print("6 Exit")

    choice = int(input())

    if choice == 1:
        library.add_book()
    elif choice == 2:
        library.add_member()
    elif choice == 3:
        library.lend_book()
    elif choice == 4:
        library.return_book()
    elif choice == 5:
        library.display_books()
    elif choice == 6:
        break