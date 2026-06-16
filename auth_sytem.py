import getpass
import datetime

# In-memory user database
users = {}

def register():
    print("\n--- Register ---")
    username = input("Enter a username: ")
    if username in users:
        print("Username already exists. Try another.")
        return
    password = getpass.getpass("Enter a password: ")
    users[username] = {"password": password, "created_at": datetime.datetime.now()}
    print("Registration successful!")

def login():
    print("\n--- Login ---")
    username = input("Enter your username: ")
    if username not in users:
        print("User not found. Please register first.")
        return None
    password = getpass.getpass("Enter your password: ")
    if users[username]["password"] == password:
        print("Login successful!")
        return username
    else:
        print("Incorrect password.")
        return None

def secured_page(username):
    print("\n--- Secured Page ---")
    print(f"Welcome, {username}! You registered on {users[username]['created_at']}.")
    print("This is a protected area only accessible after login.")

def main():
    while True:
        print("\nOptions: register | login | quit")
        choice = input("Choose an option: ").lower()
        if choice == "register":
            register()
        elif choice == "login":
            user = login()
            if user:
                secured_page(user)
        elif choice == "quit":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Try again.")

if __name__ == "__main__":
    main()
