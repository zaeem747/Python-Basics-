def addition(*numbers):
    total = 0
    for n in numbers:
        total += n
    return total

print(addition(10,80,90,20))