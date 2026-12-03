list1 = list(map(int, input("Enter the list: ").split()))

for i in range(len(list1)):
    if list1[i] > 100:
        list1[i] = "over"

print(list1)