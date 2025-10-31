import sqlite3


def create_table():
    with sqlite3.connect('catalog.db') as conn:
        cursor = conn.cursor()
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS dresses(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        photo_id TEXT,
        description TEXT,
        size TEXT,
        available INTEGER DEFAULT 1
        )
        ''')
        conn.commit()
