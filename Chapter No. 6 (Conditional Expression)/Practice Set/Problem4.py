
#Write a program to find whether a given username contains less than 10
#characters or not.

username = input("Enter Username: ")

if len(username)<10:
    print("Your username is less than 10 characters")
else:
    print("Your username is more than or equal to 10 characters")