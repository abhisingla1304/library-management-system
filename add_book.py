import utils # this will help us to add books in main file i.e utils mein jaha books = [] likha hai

def add_book():
    # yaha upper case mein input jayega and strip space ko hatayega agar galti se dali gayi toh
    books = utils.books   # shortcut reference

    book_name = input("Enter book name: ").strip().upper()

    if book_name in books:
        print(f"Book '{book_name}' already exists in the system.")
        return

    books[book_name] = {
        "status": "Available",
        "borrower": None,
        "issue_date": None
    }

    print(f"Successfully added: {book_name}")