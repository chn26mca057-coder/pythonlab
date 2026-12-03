a=input("Enter names separated by space: ").split()
count=0
for i in a:
    count+=i.lower().count('a')
print("No of occurence",count)