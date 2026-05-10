"""Module for managing a library."""

import json
from pathlib import Path
from typing import List, Optional
from books import Book


class Library:
    """Class representing a library that contains books."""
    
    def __init__(self, data_file: str = "books_data.json"):
        """
        Initialize the library.
        
        Args:
            data_file: Path to the JSON file used for storing data
        """
        data_path = Path(data_file)
        if not data_path.is_absolute():
            data_path = Path(__file__).parent / data_path
        self.data_file = data_path
        self.books: dict[int, Book] = {}  # Dictionary with id as key
        self.data_file.parent.mkdir(parents=True, exist_ok=True)
        self._load_data()
    
    def _load_data(self):
        """Load data from the JSON file."""
        if self.data_file.exists():
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    for book_data in data:
                        book = Book.from_dict(book_data)
                        self.books[book.id] = book
                print(f"✓ {len(self.books)} book(s) loaded from {self.data_file}")
            except Exception as e:
                print(f"✗ Error loading data: {e}")
        else:
            print(f"✓ New library created (file: {self.data_file})")
    
    def _save_data(self):
        """Save data to the JSON file."""
        try:
            data = [book.to_dict() for book in self.books.values()]
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"✗ Error saving data: {e}")
    
    def add_book(self, book_id: int, title: str, author: str = "") -> bool:
        """
        Add a book to the library.
        
        Args:
            book_id: Unique ID for the book
            title: Unique title for the book
            author: Optional author name
        
        Returns:
            True if the book was added, False otherwise
        """
        # Check that the ID is unique
        if book_id in self.books:
            print(f"✗ A book with ID {book_id} already exists")
            return False
        
        # Check that the title is unique
        for book in self.books.values():
            if book.title == title:
                print(f"✗ A book with the title '{title}' already exists")
                return False
        
        book = Book(id=book_id, title=title, author=author, in_library=True)
        self.books[book_id] = book
        self._save_data()
        print(f"✓ Book added: '{title}' (ID: {book_id}) - {author if author else 'Unknown author'}")
        return True
    
    def remove_book_from_library(self, book_id: int) -> bool:
        """
        Remove a book from the library (mark it as unavailable).
        
        Args:
            book_id: ID of the book to remove
        
        Returns:
            True if the book was removed, False otherwise
        """
        if book_id not in self.books:
            print(f"✗ Book with ID {book_id} not found")
            return False
        
        book = self.books[book_id]
        if not book.in_library:
            print(f"✗ The book '{book.title}' is not in the library")
            return False
        
        book.in_library = False
        self._save_data()
        print(f"✓ Book removed from the library: '{book.title}'")
        return True
    
    def return_book_to_library(self, book_id: int) -> bool:
        """
        Return a book to the library.
        
        Args:
            book_id: ID of the book to return
        
        Returns:
            True if the book was returned, False otherwise
        """
        if book_id not in self.books:
            print(f"✗ Book with ID {book_id} not found")
            return False
        
        book = self.books[book_id]
        if book.in_library:
            print(f"✗ The book '{book.title}' is already in the library")
            return False
        
        book.in_library = True
        self._save_data()
        print(f"✓ Book returned to the library: '{book.title}'")
        return True
    
    def delete_book(self, book_id: int) -> bool:
        """
        Permanently delete a book.
        
        Args:
            book_id: ID of the book to delete
        
        Returns:
            True if the book was deleted, False otherwise
        """
        if book_id not in self.books:
            print(f"✗ Book with ID {book_id} not found")
            return False
        
        book = self.books.pop(book_id)
        self._save_data()
        print(f"✓ Book deleted: '{book.title}'")
        return True
    
    def get_book(self, book_id: int) -> Optional[Book]:
        """
        Retrieve a book by its ID.
        
        Args:
            book_id: ID of the book
        
        Returns:
            The book if found, None otherwise
        """
        return self.books.get(book_id)
    
    def get_books_in_library(self) -> List[Book]:
        """Get all books currently in the library."""
        return [book for book in self.books.values() if book.in_library]
    
    def get_books_out_of_library(self) -> List[Book]:
        """Get all books currently removed from the library."""
        return [book for book in self.books.values() if not book.in_library]
    
    def get_all_books(self) -> List[Book]:
        """Get all books."""
        return list(self.books.values())
    
    def list_books(self, show_all: bool = False):
        """
        Display the library books.
        
        Args:
            show_all: If True, display all books; otherwise display only books that are in the library
        """
        if show_all:
            books = self.get_all_books()
            title = "ALL BOOKS"
        else:
            books = self.get_books_in_library()
            title = "BOOKS IN LIBRARY"
        
        if not books:
            print(f"\n{title}: No books")
            return
        
        print(f"\n{title}:")
        print("-" * 70)
        for book in sorted(books, key=lambda b: b.id):
            status = "✓ IN LIBRARY" if book.in_library else "✗ REMOVED"
            author_str = f" - {book.author}" if book.author else ""
            print(f"  ID: {book.id:3d} | {book.title:30s}{author_str:25s} | {status}")
        print("-" * 70)
