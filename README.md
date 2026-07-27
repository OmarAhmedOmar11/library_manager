# Personal Library Manager

A simple command-line app to manage a library's items — add, search,
borrow/return, and export to CSV.

## How to run

```
python3 main.py
```

A `library.db` (SQLite) file and `library.log` file will be created
automatically in the same folder the first time you run it.

## Project structure

| File | Purpose |
|---|---|
| `main.py` | CLI menu loop — the entry point |
| `library.py` | `Library` class — business logic, talks to the DB |
| `database.py` | Raw `sqlite3` connection + table setup |
| `models.py` | `Book` class and `Ebook` / `Magazine` subclasses (inheritance) |
| `exceptions.py` | Custom exceptions (`ItemNotFoundError`, etc.) |
| `logger_config.py` | Logging setup (writes to `library.log`) |


## Menu options

1. Add item (Book / Ebook / Magazine)
2. Remove item
3. List all items
4. Search items (by title/author/category)
5. Borrow item (sets a 14-day due date)
6. Return item
7. Show overdue items
8. Export everything to `library_export.csv`
0. Exit

