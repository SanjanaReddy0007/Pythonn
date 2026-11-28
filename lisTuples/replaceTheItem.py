num_list = [(10, 20, 30), (1, 2), (5, 10, 15, 45)]
# Write your code here

n = int(input())
lst = []
for i in num_list:
    last = i[:-1] + (n,)
    lst.append(last)
print(num_list)

