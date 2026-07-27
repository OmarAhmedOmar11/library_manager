import csv
import logging
from datetime import datetime, timedelta

from database import get_connection, init_db
from models import Book, Ebook, Magazine
from exceptions import ItemNotFoundError, ItemAlreadyBorrowedError, ItemNotBorrowedError

logger = logging.getLogger("library")


class Library:
    def __init__(self):
        init_db()

   
    def _row_to_object(self, row):
        common = dict(
            id=row["id"], title=row["title"], author=row["author"],
            category=row["category"], isbn=row["isbn"],
            is_borrowed=bool(row["is_borrowed"]), borrower=row["borrower"],
            due_date=row["due_date"]
        )
        if row["item_type"] == "Ebook":
            return Ebook(**common, file_size_mb=row["extra"] or 0)
        elif row["item_type"] == "Magazine":
            return Magazine(**common, issue_number=int(row["extra"] or 1))
        return Book(**common)

    def add_item(self, item_type, title, author, category, isbn, extra=None):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO items (item_type, title, author, category, isbn, extra) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (item_type, title, author, category, isbn, extra)
        )
        conn.commit()
        new_id = cur.lastrowid
        conn.close()
        logger.info(f"Added {item_type} '{title}' with id {new_id}")
        return new_id

    def remove_item(self, item_id):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT id FROM items WHERE id = ?", (item_id,))
        if cur.fetchone() is None:
            conn.close()
            raise ItemNotFoundError(f"No item with id {item_id}")
        cur.execute("DELETE FROM items WHERE id = ?", (item_id,))
        conn.commit()
        conn.close()
        logger.info(f"Removed item {item_id}")

    def list_items(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM items ORDER BY id")
        rows = cur.fetchall()
        conn.close()
        return [self._row_to_object(r) for r in rows]

    def search(self, keyword):
        conn = get_connection()
        cur = conn.cursor()
        like = f"%{keyword}%"
        cur.execute(
            "SELECT * FROM items WHERE title LIKE ? OR author LIKE ? OR category LIKE ?",
            (like, like, like)
        )
        rows = cur.fetchall()
        conn.close()
        return [self._row_to_object(r) for r in rows]

    def borrow_item(self, item_id, borrower_name, days=14):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM items WHERE id = ?", (item_id,))
        row = cur.fetchone()
        if row is None:
            conn.close()
            raise ItemNotFoundError(f"No item with id {item_id}")
        if row["is_borrowed"]:
            conn.close()
            raise ItemAlreadyBorrowedError(f"Item {item_id} is already borrowed")

        due = (datetime.now() + timedelta(days=days)).strftime("%Y-%m-%d")
        cur.execute(
            "UPDATE items SET is_borrowed=1, borrower=?, due_date=? WHERE id=?",
            (borrower_name, due, item_id)
        )
        conn.commit()
        conn.close()
        logger.info(f"Item {item_id} borrowed by {borrower_name}, due {due}")
        return due

    def return_item(self, item_id):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM items WHERE id = ?", (item_id,))
        row = cur.fetchone()
        if row is None:
            conn.close()
            raise ItemNotFoundError(f"No item with id {item_id}")
        if not row["is_borrowed"]:
            conn.close()
            raise ItemNotBorrowedError(f"Item {item_id} was not borrowed")

        cur.execute(
            "UPDATE items SET is_borrowed=0, borrower=NULL, due_date=NULL WHERE id=?",
            (item_id,)
        )
        conn.commit()
        conn.close()
        logger.info(f"Item {item_id} returned")

    def overdue_items(self):
        today = datetime.now().strftime("%Y-%m-%d")
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            "SELECT * FROM items WHERE is_borrowed=1 AND due_date < ?", (today,)
        )
        rows = cur.fetchall()
        conn.close()
        return [self._row_to_object(r) for r in rows]

    def export_csv(self, filename="library_export.csv"):
        items = self.list_items()
        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["ID", "Type", "Title", "Author", "Category",
                              "ISBN", "Borrowed", "Borrower", "Due Date"])
            for it in items:
                writer.writerow([
                    it.id, it.get_type(), it.title, it.author, it.category,
                    it.isbn, it.is_borrowed, it.borrower or "", it.due_date or ""
                ])
        logger.info(f"Exported {len(items)} items to {filename}")
        return filename
