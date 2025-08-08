n = int(input())
a = []
for i in range(n):
    a = a + [i] * i
print(a)
#[1, 2, 2]