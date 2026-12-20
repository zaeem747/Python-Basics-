from functools import reduce

# Map
# numbers = [1,2,3,4,5]

# square = lambda x:x*x

# sqlist = map(square,numbers)
# print(list(sqlist))

# Filter
# numbers = [1,2,3,4,5]

# def even(n):
#     if n%2 == 0:
#         return True
#     return False

# onlyEven = filter(even, numbers)
# print(list(onlyEven))

# Reduce

numbers = [1,2,3,4,5]

def sum(a,b):
    return a*b

total = reduce(sum, numbers)

print(total)
