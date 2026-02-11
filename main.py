# 1
import random
print(random.randint(1, 10))

# 2
lst = list(map(int, input().split()))
print([i for i in lst if i % 2 == 0])

# 3
matn = input().lower()
print(matn == matn[::-1])

# 4
a = int(input())
b = int(input())
while b:
    a, b = b, a % b
print(a)

# 5
son = int(input())
print(bin(son)[2:])
