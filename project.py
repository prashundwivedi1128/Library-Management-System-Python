import tkinter as tk  
from tkinter import messagebox  
import sqlite3  


def init_db():
    conn = sqlite3.connect('library.db')  
    c = conn.cursor()   
    c.execute('''CREATE TABLE IF NOT EXISTS books (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    author TEXT NOT NULL
                )''')   
    conn.commit()  
    conn.close()   

 
def add_book():
    title = title_entry.get()   
    author = author_entry.get()   
    if title and author:   
        conn = sqlite3.connect('library.db')
        c = conn.cursor()
        c.execute('INSERT INTO books (title, author) VALUES (?, ?)', (title, author))   
        conn.commit()
        conn.close()
        messagebox.showinfo('Success', 'Book added successfully!')   
        title_entry.delete(0, tk.END)   
        author_entry.delete(0, tk.END)   
        show_books()   
    else:
        messagebox.showerror('Error', 'Please enter valid data')  

 
def show_books():
    conn = sqlite3.connect('library.db')
    c = conn.cursor()
    c.execute('SELECT * FROM books')
    rows = c.fetchall()
    conn.close()

    book_list.delete(0, tk.END)   
    for row in rows:
        book_list.insert(tk.END, f'ID: {row[0]} | Title: {row[1]} | Author: {row[2]}')  

 
def search_book():
    query = search_entry.get()
    conn = sqlite3.connect('library.db')
    c = conn.cursor()
    c.execute('SELECT * FROM books WHERE title LIKE ?', ('%' + query + '%',))
    rows = c.fetchall()
    conn.close()

    book_list.delete(0, tk.END)
    for row in rows:
        book_list.insert(tk.END, f'ID: {row[0]} | Title: {row[1]} | Author: {row[2]}')

 
root = tk.Tk()
root.title('Library Management System')

tk.Label(root, text='Title:').grid(row=0, column=0)
title_entry = tk.Entry(root)
title_entry.grid(row=0, column=1)

tk.Label(root, text='Author:').grid(row=1, column=0)
author_entry = tk.Entry(root)
author_entry.grid(row=1, column=1)

tk.Button(root, text='Add Book', command=add_book).grid(row=2, column=0, columnspan=2, pady=5)

tk.Label(root, text='Search by Title:').grid(row=4, column=0)
search_entry = tk.Entry(root)
search_entry.grid(row=4, column=1)

tk.Button(root, text='Search', command=search_book).grid(row=5, column=0, columnspan=2, pady=5)

book_list = tk.Listbox(root, width=60)
book_list.grid(row=3, column=0, columnspan=2, pady=10)

 
def main():
    init_db()
    show_books()
    root.mainloop()

if __name__ == '__main__':
    main()









































