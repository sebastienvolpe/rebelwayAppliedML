"""Demo program for library management."""

from library import Library


def main():
    """Demonstrate the library usage."""
    
    print("\n" + "="*70)
    print("LIBRARY MANAGER".center(70))
    print("="*70 + "\n")
    
    # Create a library instance
    lib = Library("books_data.json")
    
    # Add books
    print("\n📚 ADD BOOKS:")
    print("-" * 70)
    lib.add_book(1, "1984", "George Orwell")
    lib.add_book(2, "Le Seigneur des Anneaux", "J.R.R. Tolkien")
    lib.add_book(3, "Fondation", "Isaac Asimov")
    lib.add_book(4, "Dune", "Frank Herbert")
    lib.add_book(5, "Neuromancien", "William Gibson")
    lib.add_book(6, "My Book", "Sebastien Volpe")
    lib.add_book(7, "My Book 2", "Aurelie")
    
    # Display all books currently in the library
    lib.list_books(show_all=False)
    
    # Remove a book from the library
    print("\n📖 REMOVE BOOKS:")
    print("-" * 70)
    lib.remove_book_from_library(2)
    lib.remove_book_from_library(4)
    lib.remove_book_from_library(7)
    
    # Display full library state
    lib.list_books(show_all=True)
    
    # Return a book to the library
    print("\n🔄 RETURN BOOKS:")
    print("-" * 70)
    lib.return_book_to_library(2)
    lib.return_book_to_library(7)
    
    # Display final state
    lib.list_books(show_all=True)
    
    # Display statistics
    print("\n📊 STATISTICS:")
    print("-" * 70)
    all_books = lib.get_all_books()
    in_lib = lib.get_books_in_library()
    out_lib = lib.get_books_out_of_library()
    
    print(f"Total books: {len(all_books)}")
    print(f"Books in library: {len(in_lib)}")
    print(f"Books removed: {len(out_lib)}")
    
    print("\n" + "="*70)
    print("Data has been saved to 'books_data.json'".center(70))
    print("="*70 + "\n")


if __name__ == "__main__":
    main()
