def count_evenNum(num):
    count = []
    for i in range(1,num+1):
        if i%2 == 0:
            count.append(i)
    return count

result = count_evenNum(10)
print(result)