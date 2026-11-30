nums = input().split()

seen = set()
duplicates = set()
orders = []

for num in nums:
    if num in seen:
        if num not in duplicates:
            duplicate.append(num)
            orderes.add(num)
    else:
        seen.add(num)

if orders:
    print(*duplicates)
else:
    print("No duplicates.")
