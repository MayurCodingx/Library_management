#it stores the  function, what and all user can do
import time
import sys
import json
import os
from auth import *
from storage import save_library_database

def menu():
    print("\n" + "-"*40)
    print("    USE DASHBOARD MENU:".title())
    print("-"*40)
    print('''
    1. View books from library
    2. Borrow books 
    3. Return book 
    4. My book collection 
    5. log out''')

def user_options(current_user):
    menu()
    while True:
        take_input = input("\nenter you option or m for menu: ".title())
        if take_input == "1":
           view_book() 
        elif take_input == "2":
            borrow_books(current_user)  
        elif take_input == "3":
            return_books(current_user)    
        elif take_input == "4":
            my_book(current_user)
        elif take_input == "5":
           print("logged out successfully goobye...".title())
           time.sleep(0.5)
           return
        elif take_input.lower() == 'm':
            menu()     
        else:
            print("not found please enter a valid option above...".title())    

def get_user(current_user):
    with open(file_path, "r") as file:
        user_book = json.load(file)

    for user in user_book:
        if user["name"] == current_user:
            return user

def view_book():
    print("\n" + "=" * 45)
    print("        CURRENT LIBRARY CATALOG")
    print("=" * 45)

    lib_book = load_only_library_database()

    for  book in lib_book:
        print(f"\nID: {book['id']}")
        print(f" book name: {book['title']} | author: {book['author']}".title())
        print(f" available: {book['available']} | borrower by: {book['borrowed_by']}".title())
        print("="*30)

def borrow_books(current_user):
    while True:
    
     view_book()
     print("\nbooks you can borrow:".title())
     print("-"*30)
     user_input = input("\nenter books number you want or 'n' for menu: ".title())
    
     if user_input.lower() == 'n': 
         return

     if not user_input.isdigit():
        print("please enter a valid ID..")
        continue

     target_id = int(user_input)

     lib_book = load_only_library_database()
     
     book_found = False
     for books in lib_book:
        if books["id"] == target_id:
            book_found = True
            if not books['available']:
                print("sorry! book not available...")
                break

            print("Processing borrowing book...")           
            time.sleep(0.5)
           
            books['borrowed_by'] = current_user
            books['available'] = False     
          
            print(f"\n book has been borrowed to {current_user}".title())
         
            save_library_database(lib_book)
            return
            
     if not book_found:
         print("Book ID not found! Try again.")


def return_books(current_user):
    print("\nbooks that i borrowed from library:".title())  

    lib_book = load_only_library_database()  

    for bor_book in lib_book:
        if bor_book['borrowed_by'] == current_user:
            print(f"\tID:{bor_book['id']} | Book: {bor_book['title']}")     

    while True:
        user_input = input("\n➔ which book do you want to return ID? or 'n' to menu: ")
        if user_input == 'n':
            return 

        if not user_input.isdigit():
            print("plese enter a vaild ID")
            continue

        return_book = int(user_input)
        
        ret_books = load_only_library_database()

        for bor_book in ret_books:
          if bor_book["id"] == return_book:
             
           bor_book['borrowed_by'] = None
           bor_book['available'] = True
      
           save_library_database(ret_books)
 
           print("\nbook has returned to library".title())
           break

def my_book(current_user):

    print("\n" + "=" * 40)
    print("         MY BOOKS")
    print("=" * 40)
   
    user = get_user(current_user)
    my_book = user["My book"]

    for j, section in enumerate(my_book, start=1):
       print(f"\n{j}:  {section}".title())
    
    print("\n" + "=" * 40)
    print("       YOUR BORROWED BOOKS")
    print("=" * 40)
    
    borrow_books_list = load_only_library_database()  

    for books in borrow_books_list:
        if books['borrowed_by'] == current_user:
        
         print(f'''\nID: {books['id']} | Books: {books['title']}''')

    while True:
      input_user = input("\nenter book id you want to read(or 'n' for back): ".title())
      if input_user.lower() == 'n':
    
        return
      
      if input_user.isdigit():
         take_input = int(input_user)   
         print("\nreading books: ".upper())  
         print("-"*40)
         borrow_read = load_only_library_database()  
         
         found = False
         for books in borrow_read:
             if books['id'] == take_input:
                found = True
                break
         if found == True:
                if books['id'] == take_input:
                    print(f"books naem: {books['title']}: \n".title())
                    bor_book = books['about']
                    for book in bor_book:
                     print(book)
                else:
                    print("\ninvalid number try again!".upper())   
                    continue   
      else:   
         print("invaild! enter ID")
         continue               
