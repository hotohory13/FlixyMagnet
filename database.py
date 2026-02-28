import sqlite3
import os
import sys

def get_writable_path(relative_path):
    if getattr(sys, 'frozen', False):
        base_dir = os.path.dirname(sys.executable)
    else:
        base_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_dir, relative_path)

def connect_db():
    return sqlite3.connect(get_writable_path('flixy.db'))


def create_tables():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        username TEXT PRIMARY KEY,
        password TEXT NOT NULL
    )
    ''')
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS watchlist (
        username TEXT,
        movie_id TEXT,
        FOREIGN KEY(username) REFERENCES users(username)
    )
    ''')
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS watched (
        username TEXT,
        movie_id TEXT,
        FOREIGN KEY(username) REFERENCES users(username)
    )
    ''')
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS movies (
        id TEXT PRIMARY KEY,
        details TEXT
    )
    ''')
    conn.commit()
    conn.close()


def add_user(username, password):
    try:
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
        if cursor.fetchone():
            conn.close()
            return False
        cursor.execute('INSERT INTO users (username, password) VALUES (?, ?)', (username, password))
        conn.commit()
        conn.close()
        return True
    except sqlite3.DatabaseError as e:
        print(f"Error adding user: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
    return False


def authenticate_user(username, password):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE username = ? AND password = ?', (username, password))
    user = cursor.fetchone()
    conn.close()
    return user is not None


def get_watchlist(username):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute('SELECT movie_id FROM watchlist WHERE username = ?', (username,))
    watchlist = cursor.fetchall()
    conn.close()
    return [item[0] for item in watchlist]


def get_watched_movies(username):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute('SELECT movie_id FROM watched WHERE username = ?', (username,))
    watched_movies = cursor.fetchall()
    conn.close()
    return [item[0] for item in watched_movies]
    