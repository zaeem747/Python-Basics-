# Write a program to mine a log file and find out whether it contains ‘python’.

with open("log.txt") as f:
    content = f.read()

if "Python" in content:
    print("Yes python is present")
else:
    print("Yes python is not present")

