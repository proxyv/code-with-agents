import json
import os

DATA_FILE = "library_data.json"

def load_data():
    """Loads data from the JSON file."""
    if not os.path.exists(DATA_FILE):
        return {"books": [], "members": []}
    try:
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {"books": [], "members": []}

def save_data(data):
    """Saves data to the JSON file."""
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=4)

def add_book(book_id, title, author, genre):
    """Adds a new book to the library."""
    data = load_data()
    
    # Check if book ID already exists
    for book in data["books"]:
        if book["id"] == book_id:
            print(f"Error: Book with ID {book_id} already exists.")
            return

    new_book = {
        "id": book_id,
        "title": title,
        "author": author,
        "genre": genre,
        "available": True,
        "borrowed_by": None
    }
    data["books"].append(new_book)
    save_data(data)
    print(f"Book '{title}' added successfully.")

def add_member(member_id, name, age, contact):
    """Adds a new member to the library."""
    data = load_data()
    
    # Check if member ID already exists
    for member in data["members"]:
        if member["id"] == member_id:
            print(f"Error: Member with ID {member_id} already exists.")
            return

    new_member = {
        "id": member_id,
        "name": name,
        "age": age,
        "contact": contact,
        "borrowed_books": []
    }
    data["members"].append(new_member)
    save_data(data)
    print(f"Member '{name}' added successfully.")

def issue_book(book_id, member_id):
    """Issues a book to a member."""
    data = load_data()
    
    # Find book and member
    book_found = None
    for book in data["books"]:
        if book["id"] == book_id:
            book_found = book
            break
            
    member_found = None
    for member in data["members"]:
        if member["id"] == member_id:
            member_found = member
            break
            
    if not book_found:
        print("Error: Book not found.")
        return
    if not member_found:
        print("Error: Member not found.")
        return
    if not book_found["available"]:
        print(f"Error: Book '{book_found['title']}' is currently issued to someone else.")
        return

    # Update records
    book_found["available"] = False
    book_found["borrowed_by"] = member_id
    member_found["borrowed_books"].append(book_id)
    
    save_data(data)
    print(f"Book '{book_found['title']}' issued to {member_found['name']}.")

def return_book(book_id):
    """Returns a book to the library."""
    data = load_data()
    
    book_found = None
    for book in data["books"]:
        if book["id"] == book_id:
            book_found = book
            break
            
    if not book_found:
        print("Error: Book not found.")
        return
    if book_found["available"]:
        print("Error: This book is not currently issued.")
        return

    member_id = book_found["borrowed_by"]
    member_found = None
    for member in data["members"]:
        if member["id"] == member_id:
            member_found = member
            break

    # Update records
    book_found["available"] = True
    book_found["borrowed_by"] = None
    if member_found:
        if book_id in member_found["borrowed_books"]:
            member_found["borrowed_books"].remove(book_id)
    
    save_data(data)
    print(f"Book '{book_found['title']}' returned successfully.")

def search_book(query):
    """Searches for books by title or author."""
    data = load_data()
    results = []
    query = query.lower()
    
    for book in data["books"]:
        if query in book["title"].lower() or query in book["author"].lower():
            results.append(book)
            
    if results:
        print(f"\nFound {len(results)} book(s):")
        for book in results:
            status = "Available" if book["available"] else "Issued"
            print(f"- ID: {book['id']}, Title: {book['title']}, Author: {book['author']}, Status: {status}")
    else:
        print("\nNo books found matching your query.")

def get_books_by_genre(genre):
    """Lists all available books in a given genre."""
    data = load_data()
    results = []
    genre = genre.lower()
    
    for book in data["books"]:
        if book["genre"].lower() == genre and book["available"]:
            results.append(book)
            
    if results:
        print(f"\nAvailable books in genre '{genre}':")
        for book in results:
            print(f"- ID: {book['id']}, Title: {book['title']}, Author: {book['author']}")
    else:
        print(f"\nNo available books found in genre '{genre}'.")

def get_borrowed_books_report():
    """Lists members who have borrowed books."""
    data = load_data()
    found = False
    
    print("\n--- Borrowed Books Report ---")
    for member in data["members"]:
        if member["borrowed_books"]:
            found = True
            print(f"Member: {member['name']} (ID: {member['id']})")
            print("  Borrowed Books:")
            for book_id in member["borrowed_books"]:
                # Find book title for better display
                book_title = "Unknown"
                for book in data["books"]:
                    if book["id"] == book_id:
                        book_title = book["title"]
                        break
                print(f"  - {book_title} (ID: {book_id})")
    
    if not found:
        print("No books are currently borrowed.")
