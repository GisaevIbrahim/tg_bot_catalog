import sqlite3


def select_all_dresses():
    with sqlite3.connect('catalog.db') as conn:
        cursor = conn.cursor()
        cursor.execute('''
        SELECT photo_id, description, size, id
        FROM dresses
        WHERE available = 1
        ''')
        return cursor.fetchall()
