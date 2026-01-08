import os
FILE = "library_books.txt"

class Book:
    def __init__(self, book_id, title, author):
        self.book_id = str(book_id)
        self.title = title.strip()
        self.author = author.strip()
    def __str__(self):
        return f"{self.book_id},{self.title},{self.author}"
    @staticmethod
    def from_string(s):
        parts = s.strip().split(",")
        if len(parts) == 3:
            return Book(parts[0], parts[1], parts[2])
        return None

class Library:
    def __init__(self, filepath=FILE):
        self.filepath = filepath
        self.books = []
        self.load_books()
    def load_books(self):
        self.books = []
        if os.path.exists(self.filepath):
            with open(self.filepath, "r", encoding="utf-8") as f:
                for line in f:
                    b = Book.from_string(line)
                    if b:
                        self.books.append(b)
    def save_books(self):
        with open(self.filepath, "w", encoding="utf-8") as f:
            for b in self.books:
                f.write(str(b) + "\n")
    def add_book(self, book):
        if any(b.book_id == book.book_id for b in self.books):
            print("Book ID already exists.")
            return False
        self.books.append(book)
        self.save_books()
        print("Book added successfully.")
        return True
    def remove_book(self, book_id):
        n = len(self.books)
        self.books = [b for b in self.books if b.book_id != str(book_id)]
        if len(self.books) < n:
            self.save_books()
            print("Book removed successfully.")
            return True
        print("Book ID not found.")
        return False
    def search(self, keyword):
        k = keyword.strip().lower()
        return [b for b in self.books if k in b.title.lower() or k in b.author.lower()]
    def display(self):
        if not self.books:
            print("No books available.")
            return
        for b in self.books:
            print(f"ID: {b.book_id}, Title: {b.title}, Author: {b.author}")

def prompt(text):
    try:
        return input(text)
    except EOFError:
        return ""

def main():
    lib = Library()
    print("\n=== Library Management System ===")
    while True:
        print("\n1. Add  2. Remove  3. Search  4. Display  5. Exit")
        choice = prompt("Choose an option: ").strip()
        if choice == "1":
            bid = prompt("Enter book ID: ")
            title = prompt("Enter title: ")
            author = prompt("Enter author: ")
            lib.add_book(Book(bid, title, author))
        elif choice == "2":
            bid = prompt("Enter book ID to remove: ")
            lib.remove_book(bid)
        elif choice == "3":
            kw = prompt("Enter keyword to search: ")
            results = lib.search(kw)
            if results:
                for b in results:
                    print(f"ID: {b.book_id}, Title: {b.title}, Author: {b.author}")
            else:
                print("No matching books found.")
        elif choice == "4":
            print("\nAll Books:")
            lib.display()
        elif choice == "5":
            print("Goodbye.")
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()
