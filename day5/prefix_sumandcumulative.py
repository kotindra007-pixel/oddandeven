arr = list(map(int, input("Enter array:").split()))
prefix_sum = []
running_total = 0
for num in arr:
    running_total += num
    prefix_sum.append(running_total)
print("Original array:", arr)
print("Prefix sum array:", prefix_sum)