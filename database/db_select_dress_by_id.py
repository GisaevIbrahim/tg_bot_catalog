import sqlite3


def select_dress_by_id(dress_id):
    with sqlite3.connect('catalog.db') as conn:
        cursor = conn.cursor()
        cursor.execute('''
        SELECT photo_id, description, size, id
        FROM dresses
        WHERE id = ?
        ''', (dress_id,))
        return cursor.fetchone()
