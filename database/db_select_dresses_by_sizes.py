import sqlite3


def select_dresses_by_sizes(size):
    with sqlite3.connect('catalog.db') as conn:
        cursor = conn.cursor()
        cursor.execute('''
        SELECT photo_id, description, size, id
        FROM dresses
        WHERE size = ?
        ''', (size,))
        return cursor.fetchall()
