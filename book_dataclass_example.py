# Refactor a standard `Book` class (with `title`, `author`, and `pages`) into a `dataclass`. Show how it automatically handles `__init__` and `__repr__`.

from dataclasses import dataclass

@dataclass
class Book:
    title: str
    author: str
    pages: int


title = input("Enter book title: ")
author = input("Enter author name: ")
pages = int(input("Enter number of pages: "))

book = Book(title, author, pages)

print("\nBook Details:")
print(book)
