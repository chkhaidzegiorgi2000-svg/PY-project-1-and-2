import json
import datetime

class Book:
    def __init__(self, title, author, year, id):
        self.__title = title
        self.__author = author
        self.__year = year
        self.__id = id

    def get_title(self): return self.__title
    def get_author(self): return self.__author
    def get_year(self): return self.__year
    def get_id(self): return self.__id

    def to_dict(self):
        return {
            "title": self.__title.title(),
            "author": self.__author.title(),
            "year": self.__year,
            "id": self.__id
        }

    @classmethod
    def from_dict(cls, data):
        return cls(data["title"], data["author"], data["year"], data["id"])

    def __str__(self):
        return (f"ID: {self.__id}\n"
                f"Title: {self.__title}\n"
                f"Author: {self.__author}\n"
                f"Year: {self.__year}\n"
                f"{'-'*24}")


class BookManager:
    def __init__(self):
        self.__booklist = []
        self.__load_list()

    def __load_list(self):
        try:
            with open("log1.json", "r") as f:
                data = json.load(f)
                self.__booklist = [Book.from_dict(d) for d in data]  
        except (FileNotFoundError, json.JSONDecodeError):
            self.__booklist = []
            with open("log1.json", "w") as f:
                json.dump([], f)

    def __save_list(self):
        with open("log1.json", "w") as f:
            json.dump([b.to_dict() for b in self.__booklist], f)

    def __generate_id(self):
        if not self.__booklist:
            return 1
        return max(b.get_id() for b in self.__booklist) + 1

    def add_book(self, title, author, year):
        title = title.title()
        author = author.title()

        for b in self.__booklist:
            if b.get_title() == title and b.get_author() == author and b.get_year() == year:
                print("-" * 24)
                print("Book already exists")
                print("-" * 24)
                return

        new_book = Book(title, author, year, self.__generate_id())
        self.__booklist.append(new_book)
        self.__save_list()
        print("-" * 24)
        print(f"Book added successfully | ID: {new_book.get_id()}")
        print("-" * 24)

    def remove_book(self, title, author, year):
        title = title.title()
        author = author.title()
        for b in self.__booklist:
            if b.get_title() == title and b.get_author() == author and b.get_year() == year:
                self.__booklist.remove(b)
                self.__save_list()
                print("─" * 24)
                print("Book removed successfully")
                print("─" * 24)
                return
        print("─" * 24)
        print("Such book couldn't be found")
        print("─" * 24)

    def remove_by_id(self, id):
        for book in self.__booklist:
            if book.get_id() == id:
                self.__booklist.remove(book)
                self.__save_list()
                print("─" * 24)
                print(f"Book with ID:{id} removed successfully")
                print("─" * 24)
                return
        print("─" * 24)
        print(f"Book with ID:{id} couldn't be found")
        print("─" * 24)

    def get_all_books(self):
        return self.__booklist

    def search_by_title(self, title):
        title = title.title()
        return [b for b in self.__booklist if b.get_title() == title]

    def search_by_author(self, author):
        author = author.title()
        return [b for b in self.__booklist if b.get_author() == author]

    def search_by_year(self, year):
        return [b for b in self.__booklist if b.get_year() == year]

    def search_by_id(self, id):
        return [b for b in self.__booklist if b.get_id() == id]


def print_results(results, search_term):
    if results:
        print("All search results below")
        print("─" * 24)
        for book in results:
            print(book)
    else:
        print("─" * 24)
        print(f"No book found for '{search_term}'")
        print("─" * 24)


def search(manager):
    print("Search Options")
    print("1. Title")
    print("2. Author")
    print("3. Year")
    print("4. ID")
    print("─" * 24)
    try:
        option = int(input("Search by: "))
        if option == 1:
            term = input("Enter Title: ")
            print_results(manager.search_by_title(term), term)
        elif option == 2:
            term = input("Enter Author: ")
            print_results(manager.search_by_author(term), term)
        elif option == 3:
            try:
                term = int(input("Enter Year: "))
                print_results(manager.search_by_year(term), term)
            except ValueError:
                print("─" * 24)
                print("Year must be a number")
                print("─" * 24)
        elif option == 4:
            try:
                term = int(input("Enter ID: "))
                print_results(manager.search_by_id(term), term)
            except ValueError:
                print("─" * 24)
                print("ID must be a number")
                print("─" * 24)
        else:
            print("─" * 24)
            print("Enter a number in range [1;4]")
            print("─" * 24)
    except ValueError:
        print("─" * 24)
        print("Enter a number")
        print("─" * 24)


def remove(manager):
    print("Remove Options")
    print("1. By ID")
    print("2. By Title, Author, Year")
    print("─" * 24)
    try:
        option = int(input("Choose: "))
        if option == 1:
            try:
                id = int(input("Enter ID: "))
                manager.remove_by_id(id)
            except ValueError:
                print("─" * 24)
                print("ID must be a number")
                print("─" * 24)
        elif option == 2:
            title = input("Enter Title: ")
            author = input("Enter Author: ")
            try:
                year = int(input("Enter Year: "))
                manager.remove_book(title, author, year)
            except ValueError:
                print("─" * 24)
                print("Year must be a number")
                print("─" * 24)
        else:
            print("─" * 24)
            print("Enter a number in range [1;2]")
            print("─" * 24)
    except ValueError:
        print("─" * 24)
        print("Enter a number")
        print("─" * 24)


def main():
    manager = BookManager()

    while True:
        print("\n====* Book Manager *====")
        print("1. Add new book")
        print("2. Search for book")
        print("3. See full list of books")
        print("4. Remove book")
        print("5. Exit")
        print("─" * 24)

        try:
            operation = int(input("Choose number: "))

            if operation == 1:
                title = input("Enter Title: ")
                author = input("Enter Author: ")
                try:
                    year = int(input("Enter Year of Release: "))
                    if year > datetime.datetime.now().year:
                        print("─" * 24)
                        print("Add the book after it's written")
                        print("─" * 24)
                    else:
                        manager.add_book(title, author, year)
                except ValueError:
                    print("─" * 24)
                    print("Year must be a number")
                    print("─" * 24)

            elif operation == 2:
                if not manager.get_all_books():
                    print("─" * 24)
                    print("No books added yet")
                    print("─" * 24)
                else:
                    search(manager)

            elif operation == 3:
                books = manager.get_all_books()
                if not books:
                    print("─" * 24)
                    print("No books added yet")
                    print("─" * 24)
                else:
                    print("─" * 24)
                    for book in books:
                        print(book)

            elif operation == 4:
                if not manager.get_all_books():
                    print("─" * 24)
                    print("No books added yet")
                    print("─" * 24)
                else:
                    remove(manager)

            elif operation == 5:
                print("Goodbye!")
                break

            else:
                print("─" * 24)
                print("Enter a number in range [1;5]")
                print("─" * 24)

        except ValueError:
            print("─" * 24)
            print("Enter a number")
            print("─" * 24)


main()