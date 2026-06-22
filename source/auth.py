#handels user, and admin validation for entering the libary, its like a security guard like login of both 
import json
import os

base_path = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.abspath(os.path.join(base_path, "..", "data", 'user.json'))
FOLDER_PATH = os.path.dirname(file_path)

base_path1 = os.path.dirname(os.path.abspath(__file__))
BOOKS_PATH = os.path.abspath(os.path.join(base_path1, "..", "data", "book.json"))
FOLDER_PATH_book = os.path.dirname(BOOKS_PATH)
    
    
def login_user(user_name,user_password):
    if not os.path.exists(file_path):
        return False
        
    with open(file_path, "r") as file: 
     all_user = json.load(file)
    
    for user in all_user:
     if user_name == user["name"] and user_password == user["password"]:
      return True
      
    return False

def login_admin(admin_pass):
    if admin_pass == "admin123":
        return True    

##for load the data from books.json
def load_only_library_database():
    if not os.path.exists(BOOKS_PATH):
        return []
    with open(BOOKS_PATH, "r") as file:
        return json.load(file)

def load_user_database():

    if not os.path.exists(FOLDER_PATH):
        os.makedirs(FOLDER_PATH)
        
    if not os.path.exists(file_path):
        with open(file_path, "w") as file:
            json.dump([], file)
        return []

    with open(file_path, "r") as file:
        try:
            return json.load(file)        
        except json.JSONDecodeError:
            return [] 