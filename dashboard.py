import tkinter as tk
from database import LibraryDB
from custom_button import HoverButton
from tkinter import messagebox

class Dashboard:
    def __init__(self, root, role):
        self.db = LibraryDB()
        self.root = root
        self.role = role
        self.root.title(f"Library Dashboard ({self.role.capitalize()})")
        self.root.geometry("600x500")

        self.title_entry = tk.Entry(root, width=40)
        self.title_entry.grid(row=0, column=1, pady=5)

        self.author_entry = tk.Entry(root, width=40)
        self.author_entry.grid(row=1, column=1, pady=5)

        tk.Label(root, text="Book Title").grid(row=0, column=0)
        tk.Label(root, text="Author").grid(row=1, column=0)

        if self.role == "admin":
            HoverButton(root, text="Add Book", command=self.add_book).grid(row=2, column=0, pady=10)
            HoverButton(root, text="Remove Book", command=self.remove_book).grid(row=2, column=1, pady=10)

        HoverButton(root, text="Search Book", command=self.search_book).grid(row=3, column=0, pady=10)
        HoverButton(root, text="Borrow Book", command=self.borrow_book).grid(row=3, column=1, pady=10)
        HoverButton(root, text="Return Book", command=self.return_book).grid(row=4, column=0, pady=10)
        HoverButton(root, text="Display Books", command=self.display_books).grid(row=4, column=1, pady=10)

        self.output = tk.Text(root, height=15, width=70)
        self.output.grid(row=5, column=0, columnspan=2, pady=20)

        self.stats_label = tk.Label(root, text="", font=("Arial", 12))
        self.stats_label.grid(row=6, column=0, columnspan=2)
        self.load_statistics()

    def display_message(self, msg):
        self.output.delete(1.0, tk.END)
        self.output.insert(tk.END, msg)

    def add_book(self):
        title = self.title_entry.get()
        author = self.author_entry.get()
        if title and author:
            self.db.add_book(title, author)
            messagebox.showinfo("Success", "Book added successfully.")
            self.load_statistics()
        else:
            messagebox.showwarning("Input Error", "Please provide Title and Author.")

    def remove_book(self):
        title = self.title_entry.get()
        if self.db.remove_book(title):
            messagebox.showinfo("Success", "Book removed successfully.")
            self.load_statistics()
        else:
            messagebox.showinfo("Not Found", "Book not found.")

    def search_book(self):
        title = self.title_entry.get()
        result = self.db.search_book(title)
        if result:
            status = "Borrowed" if result[3] else "Available"
            self.display_message(f"{result[1]} by {result[2]} - {status}")
        else:
            self.display_message("Book not found.")

    def borrow_book(self):
        title = self.title_entry.get()
        if self.db.borrow_book(title):
            messagebox.showinfo("Success", "Book borrowed successfully.")
            self.load_statistics()
        else:
            messagebox.showinfo("Unavailable", "Book not available.")

    def return_book(self):
        title = self.title_entry.get()
        if self.db.return_book(title):
            messagebox.showinfo("Success", "Book returned successfully.")
            self.load_statistics()
        else:
            messagebox.showinfo("Error", "Book not borrowed or not found.")

    def display_books(self):
        books = self.db.get_books()
        output = ""
        for book in books:
            status = "Borrowed" if book[3] else "Available"
            output += f"{book[1]} by {book[2]} - {status}\n"
        self.display_message(output)

    def load_statistics(self):
        total, available, borrowed = self.db.get_statistics()
        self.stats_label.config(text=f"Total: {total} | Available: {available} | Borrowed: {borrowed}")
