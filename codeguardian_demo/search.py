import sqlite3


def search(term):
    conn = sqlite3.connect("shop.db")
    return conn.execute("SELECT * FROM products WHERE name LIKE '%" + term + "%'").fetchall()
