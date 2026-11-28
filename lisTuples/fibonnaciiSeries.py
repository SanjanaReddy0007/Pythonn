
def fibo(n):
    if (n <= 1) :
        return 1
    return fibo(n - 1) + fibo(n - 2)


def fibo_series(n):
    lst = []
    for i in range(n):
        term = fibo(n)
        lst.append(term)
    return lst


n = int(input())
res = fibo(n)
print(res)
