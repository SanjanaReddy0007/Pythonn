num = list(map(int,input().split()))
n = int(input())

res = []

for i in set(nums):
    if nums.count(i) == n:
        res.append(nums)

res.sort()
print(*res)


