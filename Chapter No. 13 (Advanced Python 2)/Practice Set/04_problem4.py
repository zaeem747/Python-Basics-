# Write a program to filter a list of numbers which are divisible by 5

def divisibleBy5(n):
    if n%5 == 0:
        return True
    return False

a = [2,20,5,93,689,35]

f = filter(divisibleBy5, a)
print(list(f))