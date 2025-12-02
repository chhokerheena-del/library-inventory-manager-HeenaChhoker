"""
Library Inventory Manager

Handles the collection of books, JSON file saving/loading,
search operations, issuing/returning, and error handling.
"""

import json
import logging
from pathlib import Path
from .book import Book

logger = logging.getLogger(__name__)

class LibraryInventory:
    def __init__(self, file_path: Path):
        self.file_path = file_path
        self.books = []
        self.load()

    def load(self):
        if not self.file_path.exists():
            logger.info("No catalog found. Starting fresh.")
            self.books = []
            return

        try:
            with self.file_path.open("r", encoding="utf-8") as f:
                data = json.load(f)
            self.books = [Book(**item) for item in data]
        except json.JSONDecodeError:
            logger.error("Corrupted JSON file. Starting with empty data.")
            self.books = []

    def save(self):
        try:
            self.file_path.parent.mkdir(parents=True, exist_ok=True)
            with self.file_path.open("w", encoding="utf-8") as f:
                json.dump([book.to_dict() for book in self.books], f, indent=2)
        except Exception as e:
            logger.exception("Error saving file: %s", e)

    def add_book(self, book: Book):
        if any(b.isbn == book.isbn for b in self.books):
            logger.error("Duplicate ISBN.")
            return False
        self.books.append(book)
        self.save()
        return True

    def find_by_isbn(self, isbn: str):
        return next((b for b in self.books if b.isbn == isbn), None)

    def search_by_title(self, title: str):
        return [b for b in self.books if title.lower() in b.title.lower()]

    def display_all(self):
        return [str(b) for b in self.books]

    def issue_book(self, isbn: str):
        book = self.find_by_isbn(isbn)
        if book and book.issue():
            self.save()
            return True
        return False

    def return_book(self, isbn: str):
        book = self.find_by_isbn(isbn)
        if book and book.return_book():
            self.save()
            return True
        return False
