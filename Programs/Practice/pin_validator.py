
pin = input("Enter Pin: ")

special_chars = "!@#$%^&*()_+-=[]{}|;:',.<>?/"

has_digit = False
has_alpha = False
has_special = False
if len(pin) != 3:
    print("Pin Must be 3 Digits")
else:
    for ch in pin:
        if ch.isdigit():
            has_digit = True
        if ch in special_chars:
            has_special = True
        if ch.isalpha():
            has_alpha = True
    if has_alpha or has_special:
        print("Invalid Pin, Something went wrong!")
    else:
        print("Valid Pin ✅")