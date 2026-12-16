arr = list(map(int, input("").split()))
print("Using index")
for i in range(len(arr)):
    print(arr[i], end=" ")
print("\nUsing element")
for x in arr:
    print(x, end=" ")