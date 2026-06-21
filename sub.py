# arr = [2,1,5,1,3,2]
# k = 3
# max_sum = 0
# for i in range(len(arr) - k + 1):
#     current_sum = 0
#     for j in range(i,i+k):
#         current_sum+=arr[j]
#     if current_sum>max_sum:
#         max_sum = current_sum 
# print("Maximum sum is:",max_sum)

# arr = [1, 4, 20, 3, 10, 5]
# target = 33
# for i in range(len(arr)):
#     current_sum = 0
#     for j in range(i, len(arr)):
#         current_sum += arr[j]
#         if current_sum == target:
#             print(arr[i:j+1])            
#             break


# arr = [1, 4, 20, 3, 10, 5]
# target = 33
# L = 0
# current_sum = 0
# for R in range(len(arr)):
#     current_sum += arr[R]
#     while current_sum > target:
#         current_sum -= arr[L]
#         L += 1
#     if current_sum == target:
#         print( arr[L:R+1])
#         break
    


# arr = [1, 2, 3, 1, 2, 3, 4]
# max_len = 0
# result = []
# for i in range(len(arr)):
#     temp = []
#     for j in range(i, len(arr)):
#         if arr[j] in temp:
#             break
#         temp.append(arr[j])
#     if len(temp) > max_len:
#         max_len = len(temp)
#         result = temp[:]
# print("Longest subarray:", result)
# print("Length:", max_len)

# arr = [1, 2, 3, 1, 2, 3, 4]
# L = 0
# window = []
# max_len = 0
# start = 0
# for R in range(len(arr)):
#     while arr[R] in window:
#         window.remove(arr[L])
#         L += 1
#     window.append(arr[R])
#     if len(window) > max_len:
#         max_len = len(window)
#         start = L
# print("Longest subarray:", arr[start:start + max_len])
# print("Length:", max_len)


s = "abcabcbb"
L = 0
seen = set()
max_len = 0
start = 0
for R in range(len(s)):
    while s[R] in seen:
        seen.remove(s[L])
        L += 1
    seen.add(s[R])
    if R - L + 1 > max_len:
        max_len = R - L + 1
        start = L
print("Substring:", s[start:start + max_len])
print("Length:", max_len)