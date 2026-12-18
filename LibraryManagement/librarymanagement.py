import json


class Book:
    def __init__(self, book_id, title, author, quantity):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.quantity = quantity


class Member:
    def __init__(self, member_id, name, email):
        self.member_id = member_id
        self.name = name
        self.email = email


class Library:
    # Add Book
    def addbook(self):
        book_id = int(input("Enter book id: "))
        title = input("Enter title: ")
        author = input("Enter author name: ")
        quantity = int(input("Enter quantity: "))

        b1 = Book(book_id, title, author, quantity)
        try:
            with open("library.json", "r") as file:
                data = json.load(file)
                book_data = {
                    "book_id": b1.book_id,
                    "title": b1.title,
                    "author": b1.author,
                    "quantity": b1.quantity,
                }
            data["books"].append(book_data)

            with open("library.json", "w") as file:
                json.dump(data, file, indent=4)
                print("Book Added Sucessfully")

        except FileNotFoundError:
            print("File Not Found")
        except json.JSONDecodeError:
            print("JSON file is empty or contains invalid data")

    # View book
    def viewbook(self):
        try:
            with open("library.json", "r") as file:
                data = json.load(file)
                print("======== Book Details ========")
                for book in data["books"]:
                    print("Book ID: ", book["book_id"])
                    print("Book Title: ", book["title"])
                    print("Author Name: ", book["author"])
                    print("Quantity: ", book["quantity"])
                    print()

        except FileNotFoundError:
            print("File Not Found")
        except json.JSONDecodeError:
            print("JSON file is empty or contains invalid data")

    # Search book
    def searchbook(self):
        search_id = int(input("Enter the book ID to search: "))
        try:
            with open("library.json", "r") as file:
                data = json.load(file)
                for book in data["books"]:
                    if book["book_id"] == search_id:
                        print("======== Book Found ========")
                        print("Book ID: ", book["book_id"])
                        print("Book Title: ", book["title"])
                        print("Author Name: ", book["author"])
                        print("Quantity: ", book["quantity"])
                        return
                print("Book Not Found")

        except FileNotFoundError:
            print("File Not Found")
        except json.JSONDecodeError:
            print("JSON file is empty or contains invalid data")

    # update book
    def updatebook(self):
        search_id = int(input("Enter the Book ID to be updated: "))
        try:
            with open("library.json", "r") as file:
                data = json.load(file)
                for book in data["books"]:
                    if book["book_id"] == search_id:
                        print("======== Current  Details ========")
                        print("Book Title: ", book["title"])
                        print("Author: ", book["author"])
                        print("Quantity: ", book["quantity"])

                        print("\n========Enter New Details========")
                        book["title"] = input("Enter new book title: ")
                        book["author"] = input("Enter new author: ")
                        book["quantity"] = int(input("Enter new quantity: "))
                        with open("library.json", "w") as file:
                            json.dump(data, file, indent=4)

                        print("Book Updated Successfully")
                        return
                print("Book Not Found")

        except FileNotFoundError:
            print("File Not Found")
        except json.JSONDecodeError:
            print("JSON file is empty or contains invalid data")

    # delete book
    def deletebook(self):
        search_id = int(input("Enter thr Book ID to be deleted: "))
        try:
            with open("library.json", "r") as file:
                data = json.load(file)
                for book in data["books"]:
                    if book["book_id"] == search_id:
                        print("======== Book Deleted ========")
                        print("Book ID: ", book["book_id"])
                        print("Book Title: ", book["title"])
                        print("Author: ", book["author"])
                        print("Quantity: ", book["quantity"])
                        data["books"].remove(book)
                        with open("library.json", "w") as file:
                            json.dump(data, file, indent=4)
                        print("Book Deleted Sucessfully")
                        return
                print("Book Not Found")

        except FileNotFoundError:
            print("File Not Found")
        except json.JSONDecodeError:
            print("JSON file is empty or contains invalid data")

    # register member
    def registermember(self):
        member_id = int(input("Enter Member ID: "))
        name = input("Enter Member name: ")
        email = input("Enter Member Email: ")
        m1 = Member(member_id, name, email)
        try:
            with open("library.json", "r") as file:
                data = json.load(file)
                member_data = {
                    "member_id": m1.member_id,
                    "name": m1.name,
                    "email": m1.email,
                }
                data["members"].append(member_data)
            with open("library.json", "w") as file:
                json.dump(data, file, indent=4)
                print("Member Registered Sucessfully")
        except FileNotFoundError:
            print("File Not Found")
        except json.JSONDecodeError:
            print("JSON file is empty or contains invalid data")

    # view member
    def viewmember(self):
        try:
            with open("library.json", "r") as file:
                data = json.load(file)
                for member in data["members"]:
                    print("======== Member Details ========")
                    print("Member ID:", member["member_id"])
                    print("Member Name:", member["name"])
                    print("Member Email:", member["email"])
                    print()

        except FileNotFoundError:
            print("File Not Found")
        except json.JSONDecodeError:
            print("JSON file is empty or contains invalid data")

    # issue book
    def issuebook(self):
        member_id = int(input("Enter the Member ID: "))
        book_id = int(input("Enter the Book ID: "))
        try:
            with open("library.json", "r") as file:
                data = json.load(file)
                book_found = 0
                member_found = 0
                for book in data["books"]:
                    if book["book_id"] == book_id:
                        book_found = 1
                        break
                for member in data["members"]:
                    if member["member_id"] == member_id:
                        member_found = 1
                        break
                if member_found == 1 and book_found == 1:
                    for book in data["books"]:
                        if book["book_id"] == book_id:
                            if book["quantity"] > 0:
                                book["quantity"] -= 1
                                issue_book = {"bookid": book_id, "member_id": member_id}
                                data["issued_books"].append(issue_book)
                                with open("library.json", "w") as file:
                                    json.dump(data, file, indent=4)
                                    print("Book Issued Sucessfully")
                else:
                    print("Member or Book Not Found")

        except FileNotFoundError:
            print("File Not Found")
        except json.JSONDecodeError:
            print("JSON file is empty or contains invalid data")

    # return book
    def returnbbook(self):
        member_id = int(input("Enter the Member ID: "))
        book_id = int(input("Enter the Book ID: "))
        try:
            with open("library.json", "r") as file:
                data = json.load(file)
                for issue in data["issued_books"]:
                    if issue["member_id"] == member_id and issue["bookid"] == book_id:
                        for book in data["books"]:
                            if book["book_id"] == book_id:
                                book["quantity"] += 1
                                break

                        data["issued_books"].remove(issue)
                        with open("library.json", "w") as file:
                            json.dump(data, file, indent=4)
                            print("Book Returned Sucessfully")

        except FileNotFoundError:
            print("File Not Found")
        except json.JSONDecodeError:
            print("JSON file is empty or contains invalid data")

def main():
    lib1 = Library()
    choice = 0
    while choice != 10:
        print("========= Library Management System ========")
        print("1...Add Book")
        print("2...View Book")
        print("3...Search Book")
        print("4...Update Book")
        print("5...Delete Book")
        print("6...Register Member")
        print("7...View Members")
        print("8...Issue Book")
        print("9...Return Book")
        print("10...Exit")

        choice = int(input("Enter your choice: "))

        match choice:
            case 1:
                lib1.addbook()
            case 2:
                lib1.viewbook()
            case 3:
                lib1.searchbook()
            case 4:
                lib1.updatebook()
            case 5:
                lib1.deletebook()
            case 6:
                lib1.registermember()
            case 7:
                lib1.viewmember()
            case 8:
                lib1.issuebook()
            case 9:
                lib1.returnbbook()
            case 10:
                print("Exited Sucessfully")
            case _:
                print("Enter valid choice")

if __name__ == "__main__":
    main()
