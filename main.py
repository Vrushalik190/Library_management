from collections import deque
import time

books = {}                 
book_ids = set()           
borrow_requests = deque()   
search_history = []        
categories = {}             

class Node:
    def __init__(self, book_id, book_data):
        self.book_id = book_id
        self.book_data = book_data
        self.next = None


class BookLinkedList:
    def __init__(self):
        self.head = None

    def append(self, book_id, book_data):
        new_node = Node(book_id, book_data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def display(self):
        if not self.head:
            print("No books in the linked list.")
            return
        current = self.head
        print("\n--- Books in Linked List ---")
        while current:
            info = current.book_data
            status = "Available" if info["Available"] else "Borrowed"
            print(f"ID: {current.book_id} | Title: {info['Title']} | Author: {info['Author']} | Status: {status}")
            current = current.next

def add_book():
    book_id = input("Enter Book ID: ").strip()
    if book_id in book_ids:
        print("Error: Book ID already exists!")
        return

    title = input("Enter Book Title: ").strip()
    author = input("Enter Book Author: ").strip()
    category = input("Enter Book Category: ").strip()

    books[book_id] = {
        "Title": title,
        "Author": author,
        "Category": category,
        "Available": True
    }
    book_ids.add(book_id)

    if category not in categories:
        categories[category] = []
    categories[category].append(book_id)

    print("Book added successfully!")

def display_books():
    if not books:
        print("No books available in the library.")
        return

    print("\n--- All Library Books ---")
    for book_id, info in books.items():
        status = "Available" if info["Available"] else "Borrowed"
        print(f"ID: {book_id} | Title: {info['Title']} | Author: {info['Author']} | Category: {info['Category']} | Status: {status}")


def search_book():
    query = input("Enter Book ID or Title to search: ").strip()
    search_history.append(query)  

    if query in books:
        info = books[query]
        status = "Available" if info["Available"] else "Borrowed"
        print(f"\nBook Found -> ID: {query} | Title: {info['Title']} | Author: {info['Author']} | Category: {info['Category']} | Status: {status}")
        return

    found = False
    for book_id, info in books.items():
        if query.lower() in info["Title"].lower():
            status = "Available" if info["Available"] else "Borrowed"
            print(f"ID: {book_id} | Title: {info['Title']} | Author: {info['Author']} | Category: {info['Category']} | Status: {status}")
            found = True

    if not found:
        print("No matching book found.")

def add_borrow_request():
    user_name = input("Enter Student/User Name: ").strip()
    book_id = input("Enter Book ID to borrow: ").strip()

    if book_id not in book_ids:
        print("Error: Book ID does not exist.")
        return

    if not books[book_id]["Available"]:
        print("Sorry, this book is currently borrowed.")
        return

    borrow_requests.append((user_name, book_id))
    print(f"Borrowing request added for '{books[book_id]['Title']}' by {user_name}.")

def process_borrow_request():
    if not borrow_requests:
        print("No pending borrowing requests.")
        return

    user_name, book_id = borrow_requests.popleft()  
    if book_id in books and books[book_id]["Available"]:
        books[book_id]["Available"] = False
        print(f"Processed: '{books[book_id]['Title']}' (ID: {book_id}) has been issued to {user_name}.")
    else:
        print(f"Request skipped: Book ID {book_id} is no longer available.")

def view_borrow_requests():
    if not borrow_requests:
        print("No pending borrowing requests in queue.")
        return

    print("\n--- Pending Borrowing Requests ---")
    for index, (user_name, book_id) in enumerate(borrow_requests, start=1):
        title = books[book_id]["Title"] if book_id in books else "Unknown"
        print(f"{index}. User: {user_name} | Book ID: {book_id} ({title})")

def view_search_history():
    if not search_history:
        print("Search history is empty.")
        return

    print("\n--- Search History (Oldest to Latest) ---")
    for index, term in enumerate(search_history, start=1):
        print(f"{index}. {term}")

def previous_search():
    if len(search_history) < 2:
        print("No previous search available to go back to.")
        return

    current_removed = search_history.pop()
    prev_query = search_history[-1]
    print(f"Removed '{current_removed}'. Back to previous search: '{prev_query}'")

def display_linked_list():
    if not books:
        print("No books available to load into the linked list.")
        return

    linked_list = BookLinkedList()
    for book_id, info in books.items():
        linked_list.append(book_id, info)

    linked_list.display()

def display_categories():
    if not categories:
        print("No categories available.")
        return

    print("\n--- Books by Category ---")
    for category, id_list in categories.items():
        print(f"\nCategory: {category}")
        for b_id in id_list:
            info = books[b_id]
            print(f"  - ID: {b_id} | Title: {info['Title']} | Author: {info['Author']}")

def performance_test():
    print("Inserting 10,000 test book records...")
    start_time = time.time()

    for i in range(1, 10001):
        test_id = f"TEST_{i}"
        if test_id not in book_ids:
            books[test_id] = {
                "Title": f"Sample Book {i}",
                "Author": f"Author {i}",
                "Category": "Benchmark",
                "Available": True
            }
            book_ids.add(test_id)
            categories.setdefault("Benchmark", []).append(test_id)

    insert_time = time.time() - start_time

    lookup_start = time.time()
    _ = books.get("TEST_9999")
    lookup_time = time.time() - lookup_start

    print(f"Added 10,000 records in {insert_time:.4f} seconds.")
    print(f"Lookup time for 'TEST_9999': {lookup_time:.6f} seconds.")

while True:
    print("\n================================")
    print("     LIBRARY MANAGEMENT SYSTEM")
    print("================================")
    print("1. Add Book")
    print("2. Display All Books")
    print("3. Search Book")
    print("4. Add Borrowing Request")
    print("5. Process Borrowing Request")
    print("6. View Borrowing Requests")
    print("7. View Search History")
    print("8. Go Back to Previous Search")
    print("9. Display Books Using Linked List")
    print("10. Display Books by Category")
    print("11. Test 10,000 Book Records")
    print("12. Exit")

    choice = input("\nEnter your choice: ").strip()

    if choice == "1":
        add_book()
    elif choice == "2":
        display_books()
    elif choice == "3":
        search_book()
    elif choice == "4":
        add_borrow_request()
    elif choice == "5":
        process_borrow_request()
    elif choice == "6":
        view_borrow_requests()
    elif choice == "7":
        view_search_history()
    elif choice == "8":
        previous_search()
    elif choice == "9":
        display_linked_list()
    elif choice == "10":
        display_categories()
    elif choice == "11":
        performance_test()
    elif choice == "12":
        print("Thank you for using Library Management System!")
        break
    else:
        print("Invalid choice! Please enter a number between 1 and 12.")