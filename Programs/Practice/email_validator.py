
email = input("Enter Email: ")
at_rate = False
dot = False
if " " in email:
    print("Not Spaces Contain! ")
else:
    for ch in email:
        if "@" in ch:
            at_rate = True
        if "." in ch:
            dot = True
    if at_rate and dot and email.index("@") < email.index("."):
        print("Valid Email ")
    else:
        print("Invalid Email")

    