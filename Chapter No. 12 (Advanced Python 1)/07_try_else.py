try:
    a = int(input("Enter a Number: "))
    print(a)
except Exception as e:
    print(f"Error {e}")
else:
    print("I am Inside Else")