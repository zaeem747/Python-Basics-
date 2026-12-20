special_chars = "!@#$%^&*()_+-=[]{}|;:',.<>?/"

password = input("Enter Password: ")

has_digit = False
has_upper = False
has_lower =  False
has_special = False

if len(password) < 8:
    print("Weak Password! ")
else:
    for ch in password:
        if ch.isdigit():
            has_digit = True
        if ch.isupper():
            has_upper = True
        if ch.islower():
            has_lower = True
        if ch in special_chars:
            has_special = True
    if has_digit and has_upper and has_lower and has_special:
        print("Strong Password ✅")
    else:
        print("Weak Password!")