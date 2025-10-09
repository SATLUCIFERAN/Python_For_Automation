
import sqlite3

# 1. Connect to the database. If the file doesn't exist, it will be created!
# Our database file will be called 'book_inventory.db'.
connection = sqlite3.connect('book_inventory.db')

# 2. Create a cursor object. The cursor is what you use to send commands to the database.
cursor = connection.cursor()

# 3. CREATE a table to hold our book data.
# This uses the CREATE TABLE command. We define columns for id, title, and author.
cursor.execute('''
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY,
        title TEXT NOT NULL,
        author TEXT NOT NULL
    )
''')

# 4. INSERT a new book into the table.
# We use '?' placeholders for security, preventing SQL injection attacks.
new_book_title = "The Automator's Cookbook"
new_book_author = "How to beats Palpatine"
cursor.execute('INSERT INTO books (title, author) VALUES (?, ?)', (new_book_title, new_book_author))
connection.commit()
print("New book added to the database!")

# 5. SELECT all the books from the table.
# The SELECT command retrieves all the data.
cursor.execute('SELECT title, author FROM books')
all_books = cursor.fetchall()
print("\nAll books in the inventory:")
for book in all_books:
    print(f"Title: {book[0]}, Author: {book[1]}")

# 6. UPDATE a book's title.
# We'll update the title for the book by How to beats Palpatine.
cursor.execute('UPDATE books SET title = "The Automator’s Updated Cookbook" WHERE author = "How to beats Palpatine"')
connection.commit()
print("\nBook title updated!")

# 7. DELETE a book from the table.
# We'll delete a book by its title.
cursor.execute('DELETE FROM books WHERE title = "Coding for Fun"')
connection.commit()
print("The book 'Coding for Fun' has been deleted.")

# 8. Close the connection. This is important to save changes and free up resources.
connection.close()