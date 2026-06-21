
arr = [2, 1, 5, 1, 3, 2]
k = 3
window_sum = sum(arr[:k])  # 2+1+5 = 8
max_sum = window_sum
for i in range(k, len(arr)):
    window_sum = window_sum - arr[i-k] + arr[i]
    if window_sum > max_sum:
        max_sum = window_sum
print("Maximum sum:", max_sum)
