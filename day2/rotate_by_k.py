arr=list(map(int,input("Enter array element: ").split()))
k=int(input("Enter k:"))
k=k%len(arr)
left_rot=arr[k:]+arr[:k]
right_rot=arr[-k:]+arr[:-k]
print("Left Rotate by", k, ":", left_rot)
print("Right Rotate by", k, ":", right_rot)
