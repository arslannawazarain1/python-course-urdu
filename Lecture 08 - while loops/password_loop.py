# Keep asking until the password is right
password = input("Enter password: ")

while password != "chai123":
    print("Wrong password, try again.")
    password = input("Enter password: ")

print("Welcome! You are logged in.")
