import library
import os
import json

# Reset data
if os.path.exists("library_data.json"):
    os.remove("library_data.json")

print("--- Starting Verification ---")

# 1. Add Books
print("\n1. Adding Books...")
library.add_book("B001", "The Great Gatsby", "F. Scott Fitzgerald", "Classic")
library.add_book("B002", "1984", "George Orwell", "Dystopian")
library.add_book("B003", "Python Crash Course", "Eric Matthes", "Education")

# 2. Add Members
print("\n2. Adding Members...")
library.add_member("M001", "Alice", "25", "alice@example.com")
library.add_member("M002", "Bob", "30", "bob@example.com")

# 3. Issue Book
print("\n3. Issuing Book...")
library.issue_book("B001", "M001") # Success
library.issue_book("B001", "M002") # Fail - already issued
library.issue_book("B099", "M001") # Fail - book not found

# 4. Search
print("\n4. Searching...")
library.search_book("Orwell")
library.search_book("Python")

# 5. Reports
print("\n5. Reports...")
library.get_books_by_genre("Dystopian")
library.get_borrowed_books_report()

# 6. Return Book
print("\n6. Returning Book...")
library.return_book("B001") # Success
library.return_book("B001") # Fail - not issued

# 7. Final Report
print("\n7. Final Borrowed Report (Should be empty)...")
library.get_borrowed_books_report()

print("\n--- Verification Complete ---")
