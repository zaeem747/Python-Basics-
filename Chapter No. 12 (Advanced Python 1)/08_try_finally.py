try:
    a = int(input("Enter a Number: "))
    print(a)
except Exception as e:
    print(f"Error {e}")
finally:
    print("I am inside of finally")