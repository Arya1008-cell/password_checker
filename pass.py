import re

# Ask user for password
password = input("Enter your password: ")

# Conditions
min_length = len(password) >= 8
has_number = re.search(r"\d", password)
has_special = re.search(r"[!@#$%^&*(),.?\":{}|<>]", password)
has_uppercase = re.search(r"[A-Z]", password)

# Check strength
if min_length and has_number and has_special and has_uppercase:
    print("\nPassword Strength: Strong")
else:
    print("\nPassword Strength: Weak")

    print("\nRequirements missing:")

    if not min_length:
        print("- Password should be at least 8 characters long")

    if not has_number:
        print("- Add at least 1 number")

    if not has_special:
        print("- Add at least 1 special character")

    if not has_uppercase:
        print("- Add at least 1 uppercase letter")