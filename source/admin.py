#handels the admin logic and there feathers for libary
import time
import random
import json
import os
from auth import *
from storage import *

def admin_menu():
    while True:
      print('''
      ┌────────────────────────────────────────┐
      │            ADMINISTRATOR MENU          │
      └────────────────────────────────────────┘

      1. Add Book
      2. Remove Book
      3. View All Books
      4. View Users
      5. Add User
      6. remove user
      7. Logout''')
      
      take_input = input("\nenter you choice: ".title())
      if take_input == '1':
          add_book()
      elif take_input == "2":
          remove_book()    
      elif take_input == '3':
          view_all_book()
      elif take_input == "4":
          view_user()    
      elif take_input == '5':
          create_name_user()
      elif take_input == '6':
          remove_user()    
      elif take_input == '7':
          print("Logged Out Successfully....Goodbye")
          time.sleep(0.5)
          return
      else:
        print("try again")
        continue        
             
def add_book():
    print("\nadd book...".title())

    while True:
      title_input = input("\nenter book name ('n' to menu): ".title())
      if title_input == "n":
            return 

      author_input = input(f"enter author for '{title_input}' book: ".title())
      
      if not title_input or not author_input:
          print("title and author cant be empty! try again....")
          continue
      
      about_book = []
      print("\n----book summary poins-----")
      print("type each point and prees 'enter' at last for jumping for next line, prees 'f' to finish")  

      point_count = 1
      while True:  
            point_input = input(f"Point #{point_count}: ").strip()    

            if point_input == 'f':
                if point_count == 1:
                    print("you must add atleast 1 summary point")
                    continue    
                break

            about_book.append(point_input)
            point_count += 1        

      book_list = load_library_database() 
      next_id = random.randint(11, 100)
        
      book_shelf =  {
          "id": next_id,
          "title": title_input,
          "author": author_input,
          "about": about_book,
          "available": True,
          "borrowed_by": None
        }

      book_list.append(book_shelf) 
    
      save_library_database(book_list)   
    
    print(f"\n{title_input} book has been successfully added to library...".title())    

def remove_book():
    print("\nREMOVE BOOK")
    
    while True:
        lib_book = load_only_library_database()

        if not lib_book:
            print("The library catalog is currently empty.")
            return 

        for book in lib_book:
            print(f"ID: {book['id']} | Book Name: {book['title']}")

        take_input_user = input("\nEnter book ID to be removed ('n' to menu): ").strip()
        
        if not take_input_user:
            print("Can't be empty! Enter a book ID.")
            continue
        elif take_input_user.lower() == "n":
            return    
      
        if take_input_user.isdigit():
            take_input_book = int(take_input_user)
            book_found = False  
            
            target_book = None
   
            for book in lib_book:
                if book['id'] == take_input_book:  
                    print(f"\nBook found: '{book['title']}' by Author: {book['author']}") 
                    book_found = True
                    target_book = book
                    break 

            if book_found and target_book is not None:
                take_input = input("Do you want to remove this book? ('y' or 'n'): ").lower()
                
                if take_input == 'y':
                    print("Removing the book...")    
                    time.sleep(0.2)
                    
                    lib_book.remove(target_book)     
                    
                    with open(BOOKS_PATH, "w") as file:
                        json.dump(lib_book, file, indent=4)
                        
                    print(f"Successfully removed ID {take_input_book} from the library.")
                    return 
                else:
                    print("Removing cancelled, returning to main screen.")
            else:

                print("Book ID not found! Please try again.")
                
        else:
            print("Invalid entry! Please input a valid whole number ID.")


def view_all_book():
  #  load_library_database()
    print("\nshowing all books in library..".title())
    print("-"*40)

    lib_book = load_library_database()

    for  book in lib_book:
        print(f"\nID: {book['id']}")
        print(f" book name: {book['title']}".title())
        print(f" author: {book['author']}".title())
        print(f" available: {book['available']}".title())
        print(f" borrower by: {book['borrowed_by']}".title())
        print("-"*30)

def create_name_user(): 
    same_user = load_user_database()
    while True:    
        count_user = 0
        input_name = input("\nenter name (or 'n' to exit): ".title())
        if input_name == "n":
            return 

        for same in same_user:
            if same['name'] == input_name:
                count_user += 1

        if count_user >= 1:
            print("\nsame user already exists, use diffrent name!".upper())
            continue
        if input_name.isdigit():
            print("error enter name not number!")
            continue    
        input_pass = input("create password: ".title())
        print("-"*40)

        print("\nenter book that user already have with him, this will add to his own book\n".title())

        my_book_list = []
        while True: 
          add_own_book = input("enter book name (or leave empty and 'y' to finish): ")
          if add_own_book == "y":
              user_interface(input_name, input_pass, my_book_list)
              return 

          my_book_list.append(add_own_book)

        print(f"\nnew user name: '{input_name}' has been added to libarary list".title())

def user_interface(input_name, input_pass, my_book_list):

    if not os.path.exists(FOLDER_PATH):
        os.makedirs(FOLDER_PATH)

    if os.path.exists(file_path):
        with open(file_path, "r") as file:
           try: 
              users = json.load(file)
           except json.JSONDecodeError:
                users = []
    else:
        users = []

    new_user = { "name": input_name, 
               "password": input_pass,
               "borrowed_book": [],
               "view book": [],
               "My book": my_book_list  }

    users.append(new_user)

    with open(file_path, "w") as file:
        json.dump(users, file, indent=4)


def view_user():
    print("\nshowing all user..")

    with open(file_path, "r") as file:
        all_user = json.load(file)

    for j, user in enumerate(all_user, start=1):
         print(f"\nuser{j}:".upper())
         print(f"\n\tName: {user['name']}")
         print(f"\tPassword: {user['password']}")   
         print(f"\tbooks: {user['My book']}".title())   
         print(f"\tborrowed books: {user['borrowed_book']}\n")  

def remove_user():
    while True:
     rem_userid = load_user_database()
     for user in rem_userid:
       print(f"Name: {user['name']} ")

     input_user = input("enter Name of user to be removed ('n' to exit): ")
     if input_user == 'n':
         return 
 
     rem_user = load_user_database()

     found = False   
     for user in rem_user:
        if user['name'] == input_user:
           found = True 
           rem_user.remove(user)    
           break
     if found == True:
          print(f"here is data of '{input_user}': \n".title())
          print(f"\n\tName: {user['name']}")
          print(f"\tPassword: {user['password']}")   
          print(f"\tbooks: {user['My book']}".title())   
          print(f"\tborrowed books: {user['borrowed_book']}\n") 
          
          conform_input = input("do you want to delete this account? (or 'n' for cancel) ".title())
          if conform_input == 'y':
            with open(file_path, "w") as file:
              json.dump(rem_user, file, indent=4) 
            print(f"{input_user} has been removed from library!")
          break
     else:
        print("invalid user name!,try again")
        continue    