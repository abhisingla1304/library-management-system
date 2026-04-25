import utils

def return_book():
    book_name = input("Enter the book name to return: ").strip().upper()
    
    if book_name not in utils.books:
        print("This book does not belong to our library.")
        return

    book = utils.books[book_name]

    if book["status"] != "Issued":
        print("This book was never issued.")
        return

    days = input(f"How many days did you keep '{book_name}'? ").strip()

    if not days.isdigit():
        print("Invalid input! Enter a valid number.")
        return

    days = int(days)

    # Fine is being calcualted here:- 
    fine = 0 
    if days > 14:
        fine = (days - 14) * 10
  
    if fine > 0:
        print(f"Total FINE to be paid: Rs {fine}")
    else:
        print("Thank you for returning on time, NO FINE")

    # Update book details and we made default status of book i.e available...
    book["status"] = "Available"
    book["borrower"] = None
    book["issue_date"] = None

    print(f"The book '{book_name}' has been successfully returned.")