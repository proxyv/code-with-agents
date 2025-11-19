import library

def main_menu():
    while True:
        print("\n--- City Library Management System ---")
        print("1. Add Book")
        print("2. Add Member")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Search Book")
        print("6. List Available Books by Genre")
        print("7. Borrowed Books Report")
        print("8. Exit")
        
        choice = input("Enter your choice (1-8): ")
        
        if choice == '1':
            print("\n--- Add New Book ---")
            book_id = input("Enter Book ID: ")
            title = input("Enter Title: ")
            author = input("Enter Author: ")
            genre = input("Enter Genre: ")
            library.add_book(book_id, title, author, genre)
            
        elif choice == '2':
            print("\n--- Add New Member ---")
            member_id = input("Enter Member ID: ")
            name = input("Enter Name: ")
            age = input("Enter Age: ")
            contact = input("Enter Contact Info: ")
            library.add_member(member_id, name, age, contact)
            
        elif choice == '3':
            print("\n--- Issue Book ---")
            book_id = input("Enter Book ID: ")
            member_id = input("Enter Member ID: ")
            library.issue_book(book_id, member_id)
            
        elif choice == '4':
            print("\n--- Return Book ---")
            book_id = input("Enter Book ID: ")
            library.return_book(book_id)
            
        elif choice == '5':
            print("\n--- Search Book ---")
            query = input("Enter Title or Author to search: ")
            library.search_book(query)
            
        elif choice == '6':
            print("\n--- Available Books by Genre ---")
            genre = input("Enter Genre: ")
            library.get_books_by_genre(genre)
            
        elif choice == '7':
            library.get_borrowed_books_report()
            
        elif choice == '8':
            print("Exiting system. Goodbye!")
            break
            
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main_menu()
