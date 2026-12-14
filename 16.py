valid_username = "admin_user"
valid_password = "Password@123"

username = input("Enter your username: ")
password = input("Enter your password: ")

if username == valid_username:
    if password == valid_password:
        print("Login successful! Welcome,", username)
    else:
        print("Error: Incorrect password.")
else:
    print("Error: Username not found.")