arr = list(map(int,input("Enter the array:").split()))
target = int(input("Enter the target sum: "))
left = 0
window_sum = 0
min_length = float('inf')
for right in range(len(arr)):
    window_sum += arr[right]
    while window_sum >= target:

        min_length = min(min_length, right - left + 1)

        window_sum -= arr[left]
        left += 1
if min_length == float('inf'):
    print(0)
else:
    print("Minimum length:", min_length)