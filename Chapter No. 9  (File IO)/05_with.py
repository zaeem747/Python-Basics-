# f = open("second.txt")
# print(f.read())
# f.close()

with open("second.txt") as f:
    print(f.read())