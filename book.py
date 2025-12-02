"""
Book Class for Library Inventory Manager

Represents a single book with attributes such as title, author, isbn, 
and status (available/issued). Includes helper methods for issuing, 
returning, and converting to a dictionary for JSON persistence.

"""

from dataclasses import dataclass, asdict

@dataclass
class Book:
    title: str
    author: str
    isbn: str
    status: str = "available"

    def __str__(self):
        """Return readable string representation of the book."""
        return f"{self.title} by {self.author} (ISBN: {self.isbn}) - {self.status}"

    def to_dict(self):
        """Convert book object to dictionary for JSON saving."""
        return asdict(self)

    def issue(self):
        """Issue the book if available."""
        if self.status == "available":
            self.status = "issued"
            return True
        return False

    def return_book(self):
        """Return the book if it is currently issued."""
        if self.status == "issued":
            self.status = "available"
            return True
        return False

    def is_available(self):
        """Check if the book is available."""
        return self.status == "available"

