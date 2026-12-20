nums = [1, 7, 9, 7, 6, 1]

result = []

for num in nums:
    if num not in result:
        result.append(num)
print(result)