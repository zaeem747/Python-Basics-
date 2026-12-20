nums = [1, 7, 9, 3, 6, 4]
largest = nums[0]
smallest = nums[0]
for num in nums:
    if num > largest:
        largest = num
    if num < smallest:
        smallest = num
print("Largest: ", largest)
print("Smallest: ",smallest)

