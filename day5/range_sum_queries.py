arr=list(map(int, input("Enter array:").split()))
q=int(input("Enter number of queries:"))
prefix=[0]*(len(arr)+1)
for i in range(len(arr)):
    prefix[i+1]=prefix[i]+arr[i]
for _ in range(q):
    l,r=map(int, input("Enter left and right indices:").split())
    range_sum=prefix[r+1]-prefix[l]
    print(f"Sum[(l)..(r)] = {range_sum}")