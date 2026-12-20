n = int(input("Enter a Number: "))

for i in range(1,n):
    if n==2:
        print("This number is Prime")
    elif (n%i) == 0:
        print("This number is not Prime")
        break
    else:
        print("This number is Prime")
        break