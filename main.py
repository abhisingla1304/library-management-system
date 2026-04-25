# Infinite loop and we can turn it off jab karna chahe hum:
from add_book import add_book
from show_book import show_book
from issue_book import issue_book
from return_book import return_book

def library():
    while True:
        print("\n--- CAPGEMINI Library Management System ---")
        print(" 1. Add book")
        print(" 2. Show book")
        print(" 3. Issue book")
        print(" 4. Return book")
        print(" 5. Exit")

        choice = int(input("Enter your choice: "))
        if choice == 1: add_book()
        elif choice == 2: show_book()
        elif choice == 3: issue_book()
        elif choice == 4: return_book()
        elif choice == 5: 
            print("Thank You")
            break
        else:
            print("Invalid Choice(Enter number between 1 to 5)")
if __name__ == "__main__":   # Very important to run the code....
    library()

