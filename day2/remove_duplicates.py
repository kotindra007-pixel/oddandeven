arr=list(map(int,input("Enter array elements: ").split()))
seen=[]
dup=[]
for i in arr:
    if i in seen and i not in dup:
        dup.append(i)
    else:
        seen.append(i)
unique=[]
for i in arr:
    if i not in dup:
        unique.append(i)
print("Duplicate elements:", dup)
print("Without duplicate elements:", unique)