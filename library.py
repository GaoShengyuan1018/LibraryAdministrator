import os

class Library:
    def __init__(self):
        self.shelf = []

    def addBook(self):
        while True:
            print("Enter EXIT to quit(any other input will continue the process).")
            choice = input()
            if choice == "EXIT":
                break
            else:
                self.book = {}
                book_title = input("Enter Book Title: ")
                book_author = input("Enter Book Author: ")
                book_publisher = input("Enter Book Publisher: ")
                book_price = input("Enter Book Price: ")
                book_amount  = int(input("Enter Book Amount: "))
                self.book["title"] = book_title
                self.book["author"] = book_author
                self.book["publisher"] = book_publisher
                self.book["price"] = book_price
                self.book["amount"] = book_amount
                self.shelf.append(self.book)
                print("{} has been added.".format(self.book["title"]))

    def deleteBook(self):
        while True:
            print("Enter EXIT to quit(any other input will continue the process).")
            choice = input()
            if choice == "EXIT":
                break
            else:
                book_title = input("Enter Book Title: ")
                for book in self.shelf:
                    if book["title"] == book_title:
                        self.shelf.remove(book)
                        print("{} has been removed.".format(book_title))
                        break
                else:
                    print("Book {} not found.".format(book_title))

    def checkBook(self):
        for book in self.shelf:
            print("<{}> By {} {} Price:{} Amount:{}".format(book["title"], book["author"], book["publisher"], book["price"], book["amount"]))

    def lendBook(self):
        while True:
            print("Enter EXIT to quit(any other input will continue the process).")
            choice = input()
            if choice == "EXIT":
                break
            else:
                book_title = input("Enter Book Title: ")
                for book in self.shelf:
                    if book["title"] == book_title:
                        book["amount"] = book["amount"] - 1
                        print("Book {} has been lent successfully.".format(book_title))
                        break
                else:
                    print("Book {} not found.".format(book_title))

    def returnBook(self):
        while True:
            print("Enter EXIT to quit(any other input will continue the process).")
            choice = input()
            if choice == "EXIT":
                break
            else:
                book_title = input("Enter Book Title: ")
                for book in self.shelf:
                    if book["title"] == book_title:
                        book["amount"] = book["amount"] + 1
                        print("Book {} has been returned successfully.".format(book_title))
                        break
                else:
                    print("Book {} not found.".format(book_title))

    def saveToFile(self, filename="books.txt"):
        with open(filename, "w", encoding="utf-8") as f:
            for book in self.shelf:
                fields = [
                    str(book[key]).replace("|", "｜").replace("\n", " ")
                    for key in ("title", "author", "publisher", "price", "amount")
                ]
                f.write("|".join(fields) + "\n")
        print("{} books saved to {}.".format(len(self.shelf), filename))

    def loadFromFile(self, filename="books.txt"):
        if not os.path.exists(filename):
            print("File {} not found.".format(filename))
            return
        count = 0
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                line = line.rstrip("\n")
                if not line.strip():
                    continue
                parts = line.split("|")
                if len(parts) != 5:
                    print("Skipping invalid line: {}".format(line))
                    continue
                title, author, publisher, price, amount = [
                    part.replace("｜", "|").strip() for part in parts
                ]
                try:
                    amount = int(amount)
                except ValueError:
                    print("Skipping line with invalid amount: {}".format(line))
                    continue
                self.shelf.append({
                    "title": title,
                    "author": author,
                    "publisher": publisher,
                    "price": price,
                    "amount": amount,
                })
                count += 1
        print("{} books loaded from {}.".format(count, filename))
