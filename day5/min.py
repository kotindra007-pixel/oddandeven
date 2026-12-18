arr=list(map(int,input("Enter the array:").split()))
k=int(input("Enter window size : "))
if k>len(arr) or k<=0:
    print("Invalid window size")
else:
    window_sum=sum(arr[:k])
    min_sum=window_sum
    best_start=0
for i in range(k,len(arr)):
    window_sum+=arr[i]-arr[i-k]
    if window_sum<min_sum:
        min_sum=window_sum
        best_start=i-k+1
print("Min_sum:", min_sum)
print("Subarray:", arr[best_start:best_start+k])