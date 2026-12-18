arr = [1, 7, 3, 6, 5, 6]
n = 0
for _ in arr:
    n += 1
total_sum = 0
for num in arr:
    total_sum += num
left_sum = 0
for i in range(n):
    right_sum = total_sum - left_sum - arr[i]
    print(f"Index {i} (Value {arr[i]}): Left Sum = {left_sum}, Right Sum = {right_sum}")
    if left_sum == right_sum:
        print(f"--> Equilibrium found at index {i}!")
    left_sum += arr[i]