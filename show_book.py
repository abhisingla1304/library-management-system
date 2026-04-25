import utils

def show_book():
    books = utils.books

    if not books:
        print("No books available.")
        return

    print("\n--- Library Stock ---")

    for name, details in books.items():
        status = details.get("status", "Available")
        borrower = details.get("borrower", "None")

        print(f"Book: {name} | Status: {status} | Borrower: {borrower}")