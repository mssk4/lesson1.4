n = int(input())
a = [0] * n
summ = 0
for i in range(n):
    elem = int(input())
    a[i] = elem
    if i % 2 == 0:
        summ += elem
print(summ)