nums = [10, 2, -2, -20, 10]
target = -10
prefix_map = {0: -1}
current_sum = 0
found = False
for i in range(len(nums)):
    current_sum += nums[i]

    needed = current_sum - target
    if needed in prefix_map:
        start_index = prefix_map[needed] + 1
        end_index = i
        print(f"Subarray found from index {start_index} to {end_index}: {nums[start_index:end_index + 1]}")
        found = True
        break
    if current_sum not in prefix_map:
        prefix_map[current_sum] = i
if not found:
    print("No subarray with the given target sum exists.")