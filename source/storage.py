
import json
import os

from auth import BOOKS_PATH, FOLDER_PATH_book

##creating logic for books so it can create in book.json
def load_library_database():
    if not os.path.exists(FOLDER_PATH_book):
        os.makedirs(FOLDER_PATH_book)

    books = []

    if os.path.exists(BOOKS_PATH) and os.path.getsize(BOOKS_PATH) > 0:
        with open(BOOKS_PATH, "r") as file:
            try:
                books = json.load(file)
            except json.JSONDecodeError:
                books = []
                                    
    return books

def save_library_database(books):
    with open(BOOKS_PATH, "w") as file:
        json.dump(books, file, indent=4)



