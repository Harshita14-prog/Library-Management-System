import mysql.connector
from mysql.connector import Error

class LibraryDB:
    def __init__(self):
        try:
            self.connection = mysql.connector.connect(
                host='localhost',
                user='root',
                password='',
                database='library_db'
            )
            self.cursor = self.connection.cursor()
            print("Connected to database successfully.")
        except Error as e:
            print(f"Error: {e}")
            exit()

    def add_book(self, title, author):
        query = "INSERT INTO books (title, author) VALUES (%s, %s)"
        self.cursor.execute(query, (title, author))
        self.connection.commit()

    def remove_book(self, title):
        query = "DELETE FROM books WHERE title = %s"
        self.cursor.execute(query, (title,))
        self.connection.commit()
        return self.cursor.rowcount

    def search_book(self, title):
        query = "SELECT * FROM books WHERE title = %s"
        self.cursor.execute(query, (title,))
        return self.cursor.fetchone()

    def borrow_book(self, title):
        query = "UPDATE books SET is_borrowed = TRUE WHERE title = %s AND is_borrowed = FALSE"
        self.cursor.execute(query, (title,))
        self.connection.commit()
        return self.cursor.rowcount

    def return_book(self, title):
        query = "UPDATE books SET is_borrowed = FALSE WHERE title = %s AND is_borrowed = TRUE"
        self.cursor.execute(query, (title,))
        self.connection.commit()
        return self.cursor.rowcount

    def get_books(self):
        self.cursor.execute("SELECT * FROM books")
        return self.cursor.fetchall()

    def get_statistics(self):
        self.cursor.execute("SELECT COUNT(*) FROM books")
        total = self.cursor.fetchone()[0]
        self.cursor.execute("SELECT COUNT(*) FROM books WHERE is_borrowed = TRUE")
        borrowed = self.cursor.fetchone()[0]
        available = total - borrowed
        return total, available, borrowed
