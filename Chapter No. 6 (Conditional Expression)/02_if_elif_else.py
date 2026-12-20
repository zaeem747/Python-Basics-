# a = int(input("Enter a Number: "))
# if a >= 18:
#     print("You are above the age of consent")
# elif a<0:
#     print("You Enter the invalid age")
# elif a==0:
#     print("You Enter 0 which is the invalid age")
# else:
#     print("You are below the age of consent")

cars = ['audi', 'bmw', 'subaru', 'toyota']

for car in cars:
    if car == "bmw":
        print(car.upper())
    else:
        print(car.lower())