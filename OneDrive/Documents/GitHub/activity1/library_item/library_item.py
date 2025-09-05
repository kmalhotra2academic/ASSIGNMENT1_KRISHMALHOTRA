""""
Description: A class to manage LibraryItem objects.
"""
__author__ = "Krish Malhotra"
__version__ = "1.0"

# library_item.py   

from genre import Genre


class LibraryItem:
    """
    A class to represent a library item.
    """

    def __init__(self, title: str, author: str, genre: Genre): 
        #validate and set title
        if not title or not title.strip(): 
            raise ValueError("Title cannot be empty.")
        self._title = title.strip()

        #validate and set author
        if not author or not author.strip():
            raise ValueError("Author cannot be blank.")
        self.__author = author.strip()

        #validate and set genre
        if not isinstance(genre, Genre):
            raise ValueError("Invalid Genre.")
        self.__genre = genre

    # Accessors (using @property)

    @property
    def title(self) -> str:
        return self.__title

    @property
    def author(self) -> str:
        return self.__author

    @property
    def genre(self) -> Genre:
        return self.__genre