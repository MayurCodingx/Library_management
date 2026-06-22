
from auth import login_user, login_admin
from user import user_options
from admin import admin_menu
import sys

def print_title_box(text):
    width = 44
    centered_text = text.upper().center(width)
    print(f"\n ┌{'─' * width}┐")
    print(f" │{centered_text}│")
    print(f" └{'─' * width}┘")

print_title_box("Welcome To Library App")

def entery_people(option_login):
    current_user = None
    while True:
        if option_login == '1':
            user_name = input("\t\n➔ dear User enter your username: ".title())
            if user_name == "":
                print("cant be empty, try again!")
                continue
            
            user_password = input("\t➔ enter you pass: ")
            if user_password == "":
                print("cant be empyt, try again!")

            if login_user(user_name, user_password):
                print(f"\nsuccessfully login in...{user_name}".title())
                current_user = user_name

                user_options(current_user)
                break
            else:
                 print('❌ wrong pass or name try again')
  
        elif option_login == '2':
          print("\n➔ dear admin enter your pass..".title())
          admin_pass = input("➔ admin password: ".title())
          if admin_pass == "":
             print("cant be empty!")
             continue

          if login_admin(admin_pass):
              print("welcome admin".title()) 
              admin_menu()  
              break
          else:
               print("wrong pass try again")

        elif option_login == '3':
            print("\nExiting....Goodbye")
            sys.exit()       
 
def admorusr():
    
    while True:
     print("\n\tchoice to login".upper())
     print("\n1. User Account login \n2. Admin login \n3. Exit Application")

     print("-"*22)
 
     option_login = input("\n➔ enter your choice: ".title())
     if  option_login not in ['1', '2', '3']:
         print("❌ wrong entery! try again")
         continue
     entery_people(option_login)
     

if __name__ == "__main__":
    admorusr()
 