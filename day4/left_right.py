arr=sorted(map(int,input("Enter a array: ").split()))
left,right=0, len(arr)-1
target=int(input("target: "))
found=False

while left < right:
    current_sum = arr[left]+arr[right]
    if current_sum==target:
        print("pair found:", arr[left], arr[right])
        found = True
        break
    elif current_sum < target:
        left+=1
    else:
        right-=1
if not found:
    print("No pair found")