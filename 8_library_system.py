'''
Program: library_system.py
Course: FODS
Assignment: 3
Description: Library management system with Book and Library classes supporting borrow, return, and search operations using file handling and OOP encapsulation.
'''

import csv


class Book:
    def __init__(self, book_id, title, author, copies):
        self.__book_id   = book_id
        self.__title     = title
        self.__author    = author
        self.__copies    = copies
        self.__available = copies

    def get_id(self):       return self.__book_id
    def get_title(self):    return self.__title
    def get_author(self):   return self.__author
    def get_available(self): return self.__available
    def get_copies(self):   return self.__copies

    def reduce_stock(self):  self.__available -= 1
    def restore_stock(self): self.__available += 1

    def to_dict(self):
        return {
            'book_id'  : self.__book_id,
            'title'    : self.__title,
            'author'   : self.__author,
            'copies'   : self.__copies,
            'available': self.__available
        }

    @staticmethod
    def from_dict(data):
        b = Book(data['book_id'], data['title'], data['author'], int(data['copies']))
        b._Book__available = int(data['available'])
        return b


class Library:
    def __init__(self, filename='library.csv'):
        self.__filename  = filename
        self.__catalogue = []
        self.__load()

    def __load(self):
        try:
            with open(self.__filename, 'r', newline='') as f:
                for row in csv.DictReader(f):
                    self.__catalogue.append(Book.from_dict(row))
        except FileNotFoundError:
            pass
        except Exception as e:
            print(f"Load error: {e}")

    def __save(self):
        try:
            with open(self.__filename, 'w', newline='') as f:
                fields = ['book_id', 'title', 'author', 'copies', 'available']
                w = csv.DictWriter(f, fieldnames=fields)
                w.writeheader()
                for b in self.__catalogue:
                    w.writerow(b.to_dict())
        except Exception as e:
            print(f"Save error: {e}")

    def add_book(self, book):
        self.__catalogue.append(book)
        self.__save()
        print(f"'{book.get_title()}' added to library.")

    def search_book(self, query):
        hits = [b for b in self.__catalogue
                if query.lower() in b.get_title().lower()
                or query.lower() in b.get_author().lower()]
        if hits:
            print(f"\n{len(hits)} result(s) found:")
            for b in hits:
                print(f"  [{b.get_id()}] {b.get_title()} — {b.get_author()}  ({b.get_available()}/{b.get_copies()} available)")
        else:
            print("No matching books found.")
        return hits

    def borrow_book(self, book_id):
        for b in self.__catalogue:
            if b.get_id() == book_id:
                if b.get_available() > 0:
                    b.reduce_stock()
                    self.__save()
                    print(f"Borrowed '{b.get_title()}' successfully.")
                    return True
                print(f"'{b.get_title()}' is currently unavailable.")
                return False
        print("Book ID not found.")
        return False

    def return_book(self, book_id):
        for b in self.__catalogue:
            if b.get_id() == book_id:
                if b.get_available() < b.get_copies():
                    b.restore_stock()
                    self.__save()
                    print(f"Returned '{b.get_title()}' successfully.")
                    return True
                print("All copies are already in stock.")
                return False
        print("Book ID not found.")
        return False

    def list_books(self):
        if not self.__catalogue:
            print("The library has no books yet.")
            return
        print("\n" + "-" * 72)
        print(f"{'ID':<10} {'Title':<30} {'Author':<20} {'Stock'}")
        print("-" * 72)
        for b in self.__catalogue:
            print(f"{b.get_id():<10} {b.get_title():<30} {b.get_author():<20} {b.get_available()}/{b.get_copies()}")
        print("-" * 72)


def main():
    lib = Library()

    menu = """
--- Library System ---
1. Add Book
2. Search Book
3. Borrow Book
4. Return Book
5. Show All Books
6. Exit
"""
    while True:
        print(menu)
        opt = input("Choose an option: ").strip()

        try:
            if opt == '1':
                bid    = input("Book ID: ")
                title  = input("Title: ")
                author = input("Author: ")
                qty    = int(input("Number of copies: "))
                lib.add_book(Book(bid, title, author, qty))
            elif opt == '2':
                lib.search_book(input("Search by title or author: "))
            elif opt == '3':
                lib.borrow_book(input("Book ID to borrow: "))
            elif opt == '4':
                lib.return_book(input("Book ID to return: "))
            elif opt == '5':
                lib.list_books()
            elif opt == '6':
                print("Goodbye!")
                break
            else:
                print("Invalid option. Please enter 1–6.")
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()
