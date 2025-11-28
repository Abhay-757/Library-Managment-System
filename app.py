import csv
import os 

class Mgmt:
    def __init__(self,book,member):
        self.book = book
        self.member = member

    def load_from_csv(self):
        if os.path.exists("library_data.csv"):
            with open("library_data.csv","r") as file:
                reader = csv.reader(file)
                rows = list(reader)

                if len(rows) >= 4:
                    self.book = rows[1]
                    self.member = rows[3]
    
    def save_to_csv(self):
        with open("library_data.csv","w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Books"])
            writer.writerow(self.book)
            writer.writerow(["Member"])
            writer.writerow(self.member)


    def add(self,add_books):
        self.book.append(add_books)
        print(f"{add_books} is a new book added to the library")
        self.save_to_csv()

    def remove(self,remove_books):
        self.book.remove(remove_books)
        print(f"{remove_books} book has been removed from the library")
        self.save_to_csv()


    def add_mem(self,add_members):
        self.member.append(add_members)
        print(f"{add_members} is a new subscriber")
        self.save_to_csv()

    def remove_mem(self,remove_members):
        self.member.remove(remove_members)
        print(f"{remove_members} as been unsubscribed")
        self.save_to_csv()

    def info(self):
        print(self.book)
        print(self.member)

books = ["Mmgt","Python","Java"]
aud = ["Ram","shyam","Ghansyham"]
library = Mgmt(books,aud)
library.load_from_csv()
while True:
    answer = input("Do you want to continue(Yes/No) :  ").strip().lower()
    if answer == "yes":
        user_input = input("Info/add book/remove book/add members / remove members :  ").lower().strip()
        if user_input == "info":
            library.info()
        elif user_input == "add book":
            books_add = input("Enter book name of add :  ")
            library.add(books_add)
        elif user_input == "remove book":
            books_sub = input("Enter book name to delete")
            library.remove(books_sub)
        elif user_input == "add members" or user_input == "add member":
            members_add = input("Enter member name to subccribe to library :  ")
            library.add_mem(members_add)
        elif user_input == "remove members" or user_input == "remove member":
           members_sub = input("Enter member name to unsubcribed :  ")
           library.remove_mem(members_sub)
    elif answer == "no":
        print("Thank you for using !")
        break

    else:
        print("Enter either Yes or No")

