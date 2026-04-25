import utils

def issue_book():
    book_name = input("Enter the book to issue: ").strip().upper()
    
    if book_name in utils.books:
        book = utils.books[book_name]

        if book["status"] == "Available":
            student_name = input("Enter Student Name: ").strip()

            book["status"] = "Issued"
            book["borrower"] = student_name

            print(f"Success! '{book_name}' issued to {student_name}.")
        else:
            print("Book is already issued.")
    else:
        print("Book is not in the library.")