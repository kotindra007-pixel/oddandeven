arr = list(map(int, input("Enter the array: ").split()))
k = int(input("Enter the window size k: "))
if k>len(arr) or k<=0:
    print("Invalid window size")
else:
    window_sum = sum(arr[:k])
    print("Initial Window [0..{k-1}] =  {arr[:k]} -> sum = {window_sum}")


for i in range(k, len(arr)):
    leaving = arr[i-k]
    entering = arr[i]
    window_sum = window_sum - leaving + entering
    print(f"Window [{i-k+1}..{i}] =  {arr[i-k+1:i+1]} -> sum = {window_sum}")