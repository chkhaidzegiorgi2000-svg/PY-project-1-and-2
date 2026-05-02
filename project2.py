# import json
# from datetime import datetime

# booklist = []

# try:
#     with open("log1.json", "r") as f:
#         booklist = json.load(f)
# except (FileNotFoundError, json.JSONDecodeError):
#     booklist = []
#     with open("log1.json", "w") as f:
#         json.dump(booklist, f)

# class Book:
#     def __init__(self,title,author,year):
#         self.__title = title
#         self.__author = author
#         self.__year = year
#     def addbook(self):
#         book = {
#             "title": self.__title.lower(),
#             "author": self.__author.lower(),
#             "year": self.__year
#                 }
#         booklist.append(book)
#         with open("log1.json","w") as f:
#             json.dump(booklist, f, indent=4)
#         print("Book added successfully")
#     def removebook(self):
#         for book in booklist:
#             if book["title"] == self.__title.lower() and book["author"] == self.__author.lower() and book["year"] == self.__year:
#                 booklist.remove(book)
#                 with open("log1.json", "w") as f:
#                     json.dump(booklist, f, indent=4)
#                 print("------------------------")
#                 print("Book removed successfully")
#                 print("------------------------") 
#             else:
#                 print("Book not found")



# def search():
#     print("Search Options")
#     print("1. Title;")
#     print("2. Author;")
#     print("3. Year;")
#     print("--------------")
#     try:
#         searchop = int(input("Choose what do you want to search book by: "))
#         results = []
#         if searchop == 1:
#             searchtool = input("Enter Title: ").lower()
#             results = [book for book in booklist if book["title"] == searchtool]
#             if results:
#                 print("All search results below")
#                 print("------------------------")
#                 for result in results:
#                     print(f"Title: {result['title'].title()}")
#                     print(f"Author: {result['author'].title()}")
#                     print(f"Year: {result['year']}")
#                     print("------------------------")
#             else:
#                 print(f"No book with title /{searchtool}/ found")
#         elif searchop == 2:
#             searchtool = input("Enter Author: ").lower()
#             results = [book for book in booklist if book["author"] == searchtool]
#             if results:
#                 print("All search results below")
#                 print("------------------------")
#                 for result in results:
#                     print(f"Title: {result['title'].title()}")
#                     print(f"Author: {result['author'].title()}")
#                     print(f"Year: {result['year']}")
#                     print("------------------------")
#             else:
#                 print(f"No book with author /{searchtool}/ found")
#         elif searchop == 3:
#             try:
#                 searchtool = int(input("Enter Year: "))
#                 results = [book for book in booklist if book["year"] == searchtool]
#                 if results:
#                     print("All search results below")
#                     print("------------------------")
#                     for result in results:
#                         print(f"Title: {result['title'].title()}")
#                         print(f"Author: {result['author'].title()}")
#                         print(f"Year: {result['year']}")
#                         print("------------------------")
#                 else:
#                     print(f"No book with year /{searchtool}/ found")
#             except ValueError:
#                 print("------------------------")
#                 print("Year Should be an int Number")
#                 print("------------------------")
#     except ValueError:
#         print("------------------------")
#         print("Enter Number")
#         print("------------------------")
        


# def main():
#     print("====* Book Manager *===")
#     print("1. Add new book;")
#     print("2. Search for book;")
#     print("3. See full list of books;")
#     print("4. Remove book;")
#     print("5. Exit;")
#     print("-----------------------")
#     try:
#         operation = int(input("Choose number: "))
#         if operation == 1:
#             title = input("Enter Title of the Book: ")
#             author = input("Enter Author: ")
#             try:
#                 year = int(input("Enter Year of Release: "))
#                 current_year = datetime.now().year
#                 if year > current_year:
#                     print("------------------------")
#                     print("Add the book, after it's written")
#                     print("------------------------")
#                 else:
#                     book = Book(title,author,year)
#                     book.addbook()
#             except ValueError:
#                 print("------------------------")
#                 print("Year Should be an int Number")
#                 print("------------------------")
#         elif operation == 2:
#             if len(booklist)<1:
#                 print("-----------------------")
#                 print("No book added yet")
#                 print("-----------------------")
#             else:
#                search()
#         elif operation == 3:
#             if len(booklist)<1:
#                 print("-----------------------")
#                 print("No book added yet")
#                 print("-----------------------")
#             else:
#                for book in booklist:
#                     print(f"Title: {book['title'].title()}")
#                     print(f"Author: {book['author'].title()}")
#                     print(f"Year: {book['year']}")
#                     print("------------------------")
#         elif operation == 4:
#             try:
#                 title = input("Input title of book to remove: ").lower()
#                 author = input("Input author of book to remove: ").lower()
#                 year = int(input("Input year of book to remove: "))
#                 rembook = Book(title,author,year)
#                 rembook.removebook() 
#             except ValueError:
#                 print("------------------------")
#                 print("Year Should be an int Number")
#                 print("------------------------")
#         elif operation == 5:
#             exit()
#         else:
#             print("------------------------")
#             print("Enter Number in range [1;5]")
#             print("------------------------")         
                   
#     except ValueError:
#         print("------------------------")
#         print("Enter Number")
#         print("------------------------")



# while True:
#     main()

