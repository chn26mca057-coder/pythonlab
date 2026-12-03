d = {}

n = int(input("Enter the number of elements: "))

for i in range(n):
    key = input("Enter key: ")
    value = input("Enter value: ")
    d[key] = value

print("Ascending order:", dict(sorted(d.items())))
print("Descending order:", dict(sorted(d.items(), reverse=True)))