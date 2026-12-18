import library
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "books.txt")

lib = library.Library()

if os.path.exists(DATA_FILE):
    lib.loadFromFile(DATA_FILE)

while True:
    print("Option: 1.Add Book\n2.Remove Book\n3.Check Book\n4.Lend Book\n5.Return Book\n6.Save to File\n7.Load from File\n8.Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        lib.addBook()
    elif choice == 2:
        lib.deleteBook()
    elif choice == 3:
        lib.checkBook()
    elif choice == 4:
        lib.lendBook()
    elif choice == 5:
        lib.returnBook()
    elif choice == 6:
        lib.saveToFile(DATA_FILE)
    elif choice == 7:
        lib.shelf.clear()
        lib.loadFromFile(DATA_FILE)
    elif choice == 8:
        lib.saveToFile(DATA_FILE)
        break
    else:
        print("Invalid choice.")
