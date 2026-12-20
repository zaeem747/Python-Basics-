a = int(input("Enter First Number: "))
b = int(input("Enter Second Number: "))
if b == 0:
    raise ZeroDivisionError("Our program is not meant to divide by 0")
else:
    print(f"Division: {a/b}")

