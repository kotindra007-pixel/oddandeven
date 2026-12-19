arr=list(map(int,input("Enter array element: ").split()))
target=int(input("Target element: "))
seen={}
found=None
for i, x in enumerate(arr):
    need = target-x
    if need in seen:
        found=(seen[need], i)
        break
    seen[x]=i
if found:
    i,j=found
    print(f"pair indices: ({i}, {j}) -> values ({arr[i]}+{arr[j]} = {target})")
else:
    print("No pair found")