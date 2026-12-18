nums = [1, 1, 0, 8, 5, 1, 0, 9]

max_ones = 0
current_count = 0

for num in nums:
    if num == 1:
        current_count += 1
        max_ones = max(max_ones, current_count)
    else:
        current_count = 0

print("Max_ones:",max_ones)  # Output: 3
