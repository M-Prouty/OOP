import copy
from typing import Any

class Book:
    """
    Represents a library book with attributes title (str) and checked_out (bool)
    """
    
    def __init__(self, title_param : str, checked_out_param : bool = False) -> None:
        self.title = title_param
        self.checked_out = checked_out_param

    def check_out(self) -> None:
        self.checked_out = True
        # print(f"{self.title} has been checked out.")

    def return_book(self) -> None:
        self.checked_out = False
        # print(f"{self.title} has been returned.")

    def __eq__(self, other : Any) -> bool:
        # defining how two book objects are compared for equality
        return self.title == other.title
    
    def __str__(self) -> str:
        str_rep = f"{self.title} is checked out: {self.checked_out}"
        return str_rep

def main():
    hp1 = Book("Harry Potter and the Philosopher's Stone")
    hp2 = Book("Harry Potter and the Chamber of Secrets", True)
    hp3 = Book("Harry Potter and the Prisoner of Azkaban")
    hp4 = Book("Harry Potter and the Goblet of Fire", True)
    hp5 = Book("Harry Potter and the Order of the Phoenix")
    hp6 = Book("Harry Potter and the Half-Blood Prince")
    hp7 = Book("Harry Potter and the Deathly Hallows", True)
    book_shelf = [hp1, hp2, hp3, hp4, hp5, hp6, hp7]
    # for book in book_shelf:
    #     print(book)
    #     book.check_out()
    #     print(book)
    #     print()
    #     # book.return_book()
    #     # print(book)

    # prints True because they're semantically the same. 
    print(book_shelf[0] == hp1)
    # prints True because they refer to the same object. 
    print(book_shelf[0] is hp1)
    print()
    hp1_copy = copy.copy(hp1)
    # prints True because of our __eq__ method. If the two books have the same title, they are considered equal. That is true in this case, so it prints True.  
    print(hp1 == hp1_copy)
    # prints False because they're not the same object in memory. 
    print(hp1 is hp1_copy)
    
main()