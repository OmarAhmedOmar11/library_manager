from library import Library
from exceptions import ItemNotFoundError, ItemAlreadyBorrowedError, ItemNotBorrowedError
from logger_config import setup_logger

MENU = """
==== Personal Library Manager ====
1. Add item
2. Remove item
3. List all items
4. Search items
5. Borrow item
6. Return item
7. Show overdue items
8. Export to CSV
0. Exit
"""


def prompt_item_details():
    print("\nItem type: 1) Book  2) Ebook  3) Magazine")
    choice = input("Choose type: ").strip()
    title = input("Title: ").strip()
    author = input("Author: ").strip()
    category = input("Category: ").strip()
    isbn = input("ISBN: ").strip()

    item_type = "Book"
    extra = None
    if choice == "2":
        item_type = "Ebook"
        extra = float(input("File size (MB): ").strip() or 0)
    elif choice == "3":
        item_type = "Magazine"
        extra = int(input("Issue number: ").strip() or 1)

    return item_type, title, author, category, isbn, extra


def main():
    setup_logger()
    library = Library()

    while True:
        print(MENU)
        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                item_type, title, author, category, isbn, extra = prompt_item_details()
                new_id = library.add_item(item_type, title, author, category, isbn, extra)
                print(f"Added with ID {new_id}")

            elif choice == "2":
                item_id = int(input("Item ID to remove: "))
                library.remove_item(item_id)
                print("Removed.")

            elif choice == "3":
                items = library.list_items()
                print("No items in library." if not items else "")
                for item in items:
                    print(item)

            elif choice == "4":
                keyword = input("Search keyword: ").strip()
                results = library.search(keyword)
                print("No matches found." if not results else "")
                for item in results:
                    print(item)

            elif choice == "5":
                item_id = int(input("Item ID to borrow: "))
                borrower = input("Borrower name: ").strip()
                due = library.borrow_item(item_id, borrower)
                print(f"Borrowed. Due back on {due}")

            elif choice == "6":
                item_id = int(input("Item ID to return: "))
                library.return_item(item_id)
                print("Returned. Thanks!")

            elif choice == "7":
                overdue = library.overdue_items()
                print("No overdue items." if not overdue else "")
                for item in overdue:
                    print(item)

            elif choice == "8":
                filename = library.export_csv()
                print(f"Exported to {filename}")

            elif choice == "0":
                print("Goodbye!")
                break

            else:
                print("Invalid option, try again.")

        except ValueError:
            print("Invalid input — please enter numbers where expected.")
        except ItemNotFoundError as e:
            print(f"Error: {e}")
        except ItemAlreadyBorrowedError as e:
            print(f"Error: {e}")
        except ItemNotBorrowedError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")


if __name__ == "__main__":
    main()
