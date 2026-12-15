arr=list(map(int,input("Enter array elements: ").split()))
max=arr[0]
min=arr[0]
for i in arr:
    if i>max:
        max=i
    if i<min:
        min=i
print("Maximum element:", max)
print("Minimum element:", min)