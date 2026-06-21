# n = int(input())
# arr = list(map(int, input().split()))
# total = 0
# for num in arr:
#     total += num
# print(total)


# n = int(input())
# arr = list(map(int, input().split()))
# count = 0
# for num in arr:
#     if num % 2 == 0:
#         count += 1
# print(count)


# n = int(input())
# arr = list(map(int, input().split()))
# largest = arr[0]
# for num in arr:
#     if num > largest:
#         largest = num
# print(largest)


# x = input()
# rev = " "
# for ch in x:
#     rev = ch + rev
# print(rev)


n = int(input())
arr = list(map(int, input().split()))
x = int(input())
count = 0
for num in arr:
    if num == x:
        count += 1
print(count)