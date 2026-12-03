year = 2026
final = int(input("Enter final year: "))

print("Leap years are:")

for i in range(year + 1, final + 1):
    if (i % 400 == 0) or (i % 4 == 0 and i % 100 != 0):
        print(i)