
num = input()
nums = num.split(",")
mode = ""

for i in nums:
    int count = nums.count(i)
    if count > maxii:
        maxii = count
    mode = maxii

print(mode)

