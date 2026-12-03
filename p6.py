list1 = list(map(int, input("Enter first list: ").split()))
list2 = list(map(int, input("Enter second list: ").split()))

if len(list1) == len(list2):
    print("Both lists have same length")
else:
    print("Lists have different lengths")

if sum(list1) == sum(list2):
    print("Both lists have same sum")
else:
    print("Lists have different sums")

common = set(list1) & set(list2)

if common:
    print("Common elements:", common)
else:
    print("No common elements")