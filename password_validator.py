# Write a Python function validate_password(password) that checks whether a password is strong. A
# valid password must satisfy all the following conditions:
# Minimum 8 characters
# At least 1 uppercase letter
# At least 1 lowercase letter
# At least 1 digit
# At least 1 special character (@ # $ % & !)
# No spaces are allowed
password = input("Enter the password:")
def validate_password():
    if password.upper():
        print(password)
        if password.lower():
            print("Password is strong")
    else:
        print("Password is not strong")
validate_password()

        



