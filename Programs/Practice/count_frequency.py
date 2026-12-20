friut = "banana"

dict = {}
for ch in friut:
    if ch in dict:
        dict[ch] += 1
    else:
        dict[ch] = 1
print(dict)