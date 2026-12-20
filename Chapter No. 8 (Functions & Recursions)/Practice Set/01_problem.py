# Write a program using functions to find greatest of three numbers.
def greatest(a,b,c):
    if a>b and a>c:
        print(f"{a} is greatest")
    elif b>a and b>c:
        print(f"{b} is greatest")
    elif c>a and c>b:
        print(f"{c} is greatest")

greatest(678,909,565)
