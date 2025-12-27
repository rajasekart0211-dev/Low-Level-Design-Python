class Book:
    def __init__(self, title, author, genre):
        self.title = title
        self.author = author
        self.genre = genre
        self.is_available = True
    
    def __str__(self):
        return f"Title: {self.title}\nAuthor: {self.author}\nAvailable: {'Yes' if self.is_available else 'no'}"
    
class Member:
    def __init__(self, name):
        self.name = name
        self.borrowed_books = []

class LMS:
    books = []
    members = []
    logged_member = None

#END OF CLASSES=========================================>

def find_book_by_title(title):
    for book in LMS.books:
        if(book.title == title):
            return book
    return None

def find_or_create_member(name):
    for member in LMS.members:
        if(member.name == name):
            return member
        newMember = Member(name)
        LMS.members.append(newMember)
        return newMember

def add_book():
    title = input("\nEnter the title of the book: ")
    author = input("Enter the author: ")
    genre = input("Enter the genre: ")
    newBook = Book(title,author,genre)
    LMS.books.append(newBook)
    print("\nBOOK ADDED SUCCESSFULLY!")

def update_book():
    title = input("\nEnter the title  of the book to update: ")
    book = find_book_by_title(title)
    if(book == None):
        print("\nInvalid title of the book")
        return
    
    book.title = input("Enter the new title for the book: ")
    book.author = input("Enter the new author for the book: ")
    book.genre = input("Enter the new genre for the book: ")
    print("\nBOOK UPDATED SUCCESSFULLY !\n")

def delete_book():
    title = input("\nEnter the title  of the book to Delete: ")
    book = find_book_by_title(title)
    if(book == None):
        print("\nInvalid title of the book")
        return
    
    LMS.books.remove(book)
    print("\nBOOK DELETED SUCCESSFULLY !")

def add_member(name):
    newMember = Member(name)
    LMS.members.append(newMember)
    print("MEMBER ADDED SUCCESSFULLY !")

def show_all_member():
    if(len(LMS.members) == 0):
        print("\nNo members were Added!")
        return

    for member in LMS.members:
        print()
        print(member.name)
        if(len(member.borrowed_books) != 0):
            for book in member.borrowed_books:
                print(book.title)
        else:
            print("No books borrowed")

def show_all_books():
    if(len(LMS.books) == 0):
        print("\nNo Books were Added!")
        return
    
    print()
    for book in LMS.books:
        print(book)
        print("============")

def display_admin_options():
    while(True):
        print("\nLogged in as Admin.\n")
        option = int(input("1.Add a Book\n2.Update a Book\n3.Delete a Book\n4.Add Member\n5.Show All Members\n6.Show All Books\n7.Exit\n\nEnter the option: "))
        print()

        if(option == 1):
            add_book()
        elif(option == 2):
            update_book()
        elif(option == 3):
            delete_book()
        elif(option == 4):
            name = input("\nEnter the name: ")
            add_member(name)
        elif(option == 5):
            show_all_member()
        elif(option == 6):
            show_all_books()
        elif(option == 7):
            return
        else:
            print("\nInvalid Option, Try Again!")

def login_as_admin():
    username = input("\nEnter the Username: ")
    password = input("Enter the password: ")

    if(username == "Admin" and password == "password"):
        display_admin_options()
    else:
        print("\nInvalid admin Credentials.")

#END OF ADMIN FUNCTIONS =================================>

def borrow_book():
    title = input("\nEnter the title of the book: ")
    book = find_book_by_title(title)
    if(book is None):
        print("\nInvalid Book title")
        return
    if(book.is_available and len(LMS.logged_member.borrowed_books) < 5):
        LMS.logged_member.borrowed_books.append(book)
        book.is_available = False
        print("\nBook borrowed successfully")
        return
    print("\nBook is not available right now or borrowing limit is reached")

def return_book():
    title = input("\nEnter the title of the book to return: ")
    book = find_book_by_title(title)
    if(book is None):
        print("\nInvalid Book title")
        return
    if(not book.is_available and book in LMS.logged_member.borrowed_books):
        book.is_available = True
        LMS.logged_member.borrowed_books.remove(book)
        print("\nBOOK RETURNED SUCCESSFULLY !")
        return

    print("\nBOOK IS NOT BORROWED!")

def display_user_options():
    while(True):
        print("\nLogged in as User.\n")
        option = int(input("1.Borrow Book\n2.Return a Book\n3.Show All Members\n4.Show All Books\n5.Exit\n\nEnter the option: "))

        if(option == 1):
            borrow_book()
        elif(option == 2):
            return_book()
        elif(option == 3):
            show_all_member()
        elif(option == 4):
            show_all_books()
        elif(option == 5):
            return
        else:
            print("Invalid Option")

def login_as_user():
    username = input("\nEnter the Username: ")
    
    LMS.logged_member = find_or_create_member(username)

    display_user_options()

#END OF USER FUNCTIONS ===========================>

while(True):
    role = input("\nSelect the role(Admin/User): ")
    if(role.lower()=="admin"):
        login_as_admin()
    elif(role.lower()=="user"):
        login_as_user()
    else:
        print("Invalid Role, Please Try again.")