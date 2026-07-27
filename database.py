import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "library.db"


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  
    return conn


def init_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            item_type TEXT NOT NULL,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            category TEXT,
            isbn TEXT,
            extra REAL,
            is_borrowed INTEGER NOT NULL DEFAULT 0,
            borrower TEXT,
            due_date TEXT
        )
    """)
    conn.commit()
    conn.close()
