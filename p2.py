
a = [10, -5, 20, -2, 30]
positive = [i for i in a if i > 0]
print("Positive numbers:", positive)

n = int(input("Enter limit: "))
square = [i**2 for i in range(1, n+1)]
print("Squares:", square)

w = input("Enter a word: ")
vowels = [i for i in w if i.lower() in "aeiou"]
print("Vowels:", vowels)

values = [ord(i) for i in w]
print("Ordinal values:", values)