"""
Command-Line Interface for Library Inventory Manager

Provides menu-driven interface for:
- Adding books
- Issuing books
- Returning books
- Searching books
- Viewing all books
"""


import logging
from pathlib import Path
from library_manager.inventory import LibraryInventory
from library_manager.book import Book

logging.basicConfig(level=logging.INFO)

FILE = Path(__file__).resolve().parents[1] / "data" / "catalog.json"

def menu():
    inv = LibraryInventory(FILE)

    while True:
        print("\n=== Library Inventory Menu ===")
        print("1. Add Book")
        print("2. Issue Book")
        print("3. Return Book")
        print("4. View All Books")
        print("5. Search Book by Title")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            title = input("Title: ")
            author = input("Author: ")
            isbn = input("ISBN: ")
            inv.add_book(Book(title, author, isbn))
            print("Book added.")

        elif choice == "2":
            isbn = input("Enter ISBN to issue: ")
            print("Issued!" if inv.issue_book(isbn) else "Failed.")

        elif choice == "3":
            isbn = input("Enter ISBN to return: ")
            print("Returned!" if inv.return_book(isbn) else "Failed.")

        elif choice == "4":
            books = inv.display_all()
            [print(b) for b in books] if books else print("No books.")

        elif choice == "5":
            title = input("Enter title to search: ")
            results = inv.search_by_title(title)
            [print(b) for b in results] if results else print("Not found.")

        elif choice == "6":
            print("Goodbye.")
            break

        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    menu()
