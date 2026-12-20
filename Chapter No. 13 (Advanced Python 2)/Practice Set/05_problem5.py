# Write a program to find the maximum of the numbers in a list using the reduce function.

from functools import reduce

a = [2,20,5,93,689,35]

def greater(a,b):
    if a>b:
        return a
    return b

red  = reduce(greater,a)
print(red)