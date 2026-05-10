"""Module for managing books."""

from dataclasses import dataclass


@dataclass
class Book:
    """Class representing a book."""
    
    id: int
    title: str
    author: str = ""
    in_library: bool = True
    
    def __eq__(self, other):
        """Check equality based on ID and title."""
        if not isinstance(other, Book):
            return False
        return self.id == other.id and self.title == other.title
    
    def __hash__(self):
        """Allow use as a dictionary key."""
        return hash((self.id, self.title))
    
    def to_dict(self):
        """Convert the book to a dictionary for JSON serialization."""
        return {
            "id": self.id,
            "title": self.title,
            "author": self.author,
            "in_library": self.in_library
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create a book instance from a dictionary."""
        return cls(
            id=data["id"],
            title=data["title"],
            author=data.get("author", ""),
            in_library=data.get("in_library", True)
        )
