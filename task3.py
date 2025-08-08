n = int(input())
a = [0] * n
summ = 0
for i in range(n):
    elem = int(input())
    a[i] = elem
    summ += elem
print(a)
print(summ/n)