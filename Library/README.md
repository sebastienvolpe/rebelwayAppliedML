# Library Manager

A Python program to manage a collection of books in a single library.

## Features

✅ **Create books** with unique ID and unique title  
✅ **Add books** to the library  
✅ **Remove books** from the library (mark them unavailable)  
✅ **Return books** to the library  
✅ **Permanently delete books**  
✅ **List books** (in library, removed, or all)  
✅ **JSON persistence** - all data is automatically saved  

## File structure

- `books.py` - `Book` class representing a unique book
- `library.py` - `Library` class managing the book collection
- `main.py` - example usage
- `books_data.json` - data persistence file

## Quick usage

### Create a library and add books

```python
from library import Library

# Create a library (creates or loads books_data.json)
lib = Library("books_data.json")

# Add books (unique ID and title)
lib.add_book(1, "1984", "George Orwell")
lib.add_book(2, "The Lord of the Rings", "J.R.R. Tolkien")

# Display all books in the library
lib.list_books()

# Display all books (including removed)
lib.list_books(show_all=True)
```

### Remove and return books

```python
# Remove a book from the library
lib.remove_book_from_library(2)

# Return a book to the library
lib.return_book_to_library(2)

# Permanently delete a book
lib.delete_book(2)
```

### Get information

```python
# Retrieve a book by its ID
book = lib.get_book(1)

# Get all books in the library
books_available = lib.get_books_in_library()

# Get all removed books
books_out = lib.get_books_out_of_library()

# Get all books
all_books = lib.get_all_books()
```

## JSON data format

Data is saved in JSON format:

```json
[
  {
    "id": 1,
    "title": "1984",
    "author": "George Orwell",
    "in_library": true
  },
  {
    "id": 2,
    "title": "The Lord of the Rings",
    "author": "J.R.R. Tolkien",
    "in_library": false
  }
]
```

## Rules

- **IDs must be unique** - you cannot add two books with the same ID
- **Titles must be unique** - you cannot add two books with the same title
- **Single library only** - all books belong to the same library
- **Automatic persistence** - every operation updates the JSON file

## Run the demo

```bash
python main.py
```

This will display a complete feature demo.
