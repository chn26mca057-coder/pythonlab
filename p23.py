import math

a = int(input("Enter start: "))
b = int(input("Enter end: "))

for n in range(a, b + 1):
    if 1000 <= n <= 9999 and int(math.sqrt(n)) ** 2 == n:
        s = str(n)
        if int(s[0]) % 2 == 0 and int(s[1]) % 2 == 0 and int(s[2]) % 2 == 0 and int(s[3]) % 2 == 0:
            print(n)