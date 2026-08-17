import random
import string

def generate_password(length=12):
    chars = string.ascii_letters + string.digits + "!@#$^&*"
    password = ''.join(random.choice(chars) for _ in range(length))
    return password

def check_strength(password):
    score = 0
    if len(password) >= 8:
        score += 1
    if any(c.islower() for c in password):
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in "!@#$^&*" for c in password):
        score += 1

    if score <= 2:
        return "WEAK"
    elif score <= 4:
        return "MEDIUM"
    else:
        return "STRONG"


while True:
    print("\n1. Generate Password")
    print("2. Check Password Strength")
    print("3. Exit")
    choice = input("Choose: ")

    if choice == "1":
        length = int(input("Length: "))
        print("Generated:", generate_password(length))
    elif choice == "2":
        pwd = input("Enter password: ")
        print("Strength:", check_strength(pwd))
    elif choice == "3":
        break