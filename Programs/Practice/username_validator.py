username = input("Enter Username: ")
special_chars = "!@#$%^&*()_+-=[]{}|;:',.<>?/"

has_digit = False
has_special = False

if len(username)<6:
    print("Invalid Username! ")
else:
    for ch in username:
        if ch.isdigit():
            has_digit = True
        if ch in special_chars:
            has_special = True
    if username[0].isdigit() or " " in username or has_special:
        print("Invalid Username")
    else:
        print(f"Valid Username: @{username}")