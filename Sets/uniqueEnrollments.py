
enrollments = input().split()
uniq_enrollments = []

for item in enrollments:
    if item not in unique_enrollments:
        uniq_enrollments.append(item)

print(" ".join(uniq_enrollments))

