from cryptography.fernet import Fernet

'''
def write_key():
    key = Fernet.generate_key()
    with open("key.key", "wb") as key_file:
        key_file.write(key)
write_key()   '''

def load_key():
    file = open("key.key", "rb")
    key = file.read()
    file.close() 
    return key

master_pass = input("Enter the master password: ")
key = load_key() + master_pass.encode()
fer = Fernet(key)

def view():
    with open("passwords.txt", "r") as f:
        for line in f.readlines():
            data = line.rstrip()
            user, user_pwd = data.split("|")
            print("User: ", user, "| Password: ", fer.decrypt(user_pwd.encode()).decode())

def add():
    name = input("Username: ")
    password = input("Password: ")

    with open("passwords.txt", "a") as f:
        f.write(name + "|" + fer.encrypt(password.encode()).decode() + "\n")
    


while True:
    option = input("Enter view to view existing passwords/add to add new password: ").lower()
    if (option == "view"):
        view()
    elif (option == "add"):
        add()
    else:
        print("Enter a valid option to continue.")
        continue