import sqlite3


def insert_dress(photo_id: str, description: str, size: str):
    with sqlite3.connect('catalog.db') as conn:
        cursor = conn.cursor()
        cursor.execute('''
        INSERT INTO dresses (photo_id, description, size)
        VALUES (?, ?, ?)
        ''', (photo_id, description, size))
        conn.commit()
