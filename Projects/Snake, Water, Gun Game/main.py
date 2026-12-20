import random

userInt = input("Enter S, W or G")
computer = random.choice([-1,0,1])
userDict = {"s":1, "w":-1, "g":0}
reverseDict = {1:"Snake", -1:"Water", 0:"Gun"}

user = userDict[userInt]

print(f"You Choose {reverseDict[user]}\n Computer Choose {reverseDict[computer]}")

if computer == user:
    print("Game is Draw!")

else:
    if computer == -1 and user == 1:
        print("You Win!")
    elif computer == -1 and user == 0:
        print("You Lose")
    elif computer == 0 and user == 1:
        print("You Lose")
    elif computer == 0 and user == -1:
        print("You Win!")
    elif computer == 1 and user == 0:
        print("You Win!")
    elif computer == 1 and user == -1:
        print("You Lose")
    else:
        print("Something Went Wrong")


