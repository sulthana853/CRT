'''
perfix sum:one of the most important techique used to solve sub array problems
1. fast range sum queries
2.optimization
3.sliding window's alternative
4.sub array problems
5.competitive 

it reduces the repeated calculations and improves the time comlexity

what is prefix sum

stores the cumulative sum of the elements from the beginning of the array to every index

arr=[a0,a1,a2,a3]

then:
prefix[i]=arr[0]+arr[1]+arr[2]+....arr[i]



problem:

arr=[2,4,1,7,3]

find the sum from index 1 to 3

'''
arr = [2, 4, 1, 7, 3]
L = 1
R = 3
total = 0
for i in range(L, R + 1):
    total += arr[i]
print(total)

'''
i = 1 total = 4
i = 2 total = 
i = 3 total = 12

sum(1,3)
sum(0,3)
sum(2,3) complexity increases



arr = [2,4,1,7,3]
       0 1 2 3 4 
calculate the prefix :

index    arr[i]    prefix[i]

 0         2          2
 1         4          2+4=6
 2         1          6+1=7
 3         7          7+7=14
 4         3          14+3=17
prefix sum = [2,6,7,14,17]
 prefix sum formula: 
 sum = prefix[R]-prefix[L-1]   
special case:
if L = 0
sum = prefix[R]
 find sum from 1 to 3
 R = 3
 L = 1  
  sum = prefix[3] - prefix[0]
  calculate the prefix:
  prefix[i] = prefix[i - 1]+arr[i]

 '''
# *********interview approach********
arr = [2, 4, 1, 7, 3]
prefix = [0] * len(arr)
prefix[0] = arr[0]
for i in range(1, len(arr)):
    prefix[i] = prefix[i - 1] + arr[i]
L = 1
R = 3
if L == 0:
    answer = prefix[R]
else:
    answer = prefix[R] - prefix[L - 1]
print(answer)

'''
find the multiple range queries
1-4 sum
2-5 sum
0-3 sum
all queries in a single problem
'''

arr = [1, 2, 3, 4, 5]
prefix = [0] * len(arr)
prefix[0] = arr[0]
for i in range(1, len(arr)):
    prefix[i] = prefix[i - 1] + arr[i]
queries = [(1, 4), (2, 4), (0, 3)]
for L, R in queries:
    if L == 0:
        ans = prefix[R]
    else:
        ans = prefix[R] - prefix[L - 1]
    print(f"Sum from {L} to {R} =", ans)
    '''
    problem  - 3
    find the equilibrium index using prefix sum

    arr = [1,3,5,2,2]

    Left sum = 1+3 = 4
    Right sum = 2+2 = 4

    left sum = 1+3 = 4
    Right sum = 2+2 = 4

    '''
arr = [1,3,5,2,2]
prefix = [0] * len(arr)
prefix[0] = arr[0]
for i in range(1,len(arr)):
    prefix[i] = prefix[i-1] + arr[i]
total = prefix[-1]
for i in range(len(arr)):
    if i == 0:
        left_sum = 0
    else:
        left_sum = prefix[i - 1]
    right_sum = total - prefix[i]
    if left_sum == right_sum:
        print("Equilibrium Index:", i)
        break
 

'''
Kadane's algorithm:Max sub arrays problems

arr = [2,-1,3,-2,,4]
find the contiguos sub array with max sum
subarray: [-1,3,-2]  right
           [2,3]  invalid
choice-2 : start a new array
4
current_sum = 6
max_sum = max(4,6)=6

current_sum = 
'''
a = [2,-1,3,-2,4]
current_sum = 0
max_sum =0 
for i in range(len(a)):
    current_sum  = max(a[i],current_sum+a[i])
    max_sum = max(max_sum,current_sum)
print(max_sum)

'''
problem : maxium winning streak

A cricket player  gains or loses
points in each match

positivie--> won points
Negative-->lost points

The coach wants to find the longest continuous winning streak with maximum performance

but instead of returning the sum,
return the:

Maximum score
starting index
ending index
Example

Input:

sccores = [-2,4,-1,5,-3,2]

output:
maximum score = 8
start index = 1
end index = 3

'''
scores = [-2, 4, -1, 5, -3, 2]
max_sum = scores[0]
curr_sum = scores[0]
start = end = temp_start = 0
for i in range(1, len(scores)):
    if scores[i] > curr_sum + scores[i]:
        curr_sum = scores[i]
        temp_start = i
    else:
        curr_sum += scores[i]
    if curr_sum > max_sum:
        max_sum = curr_sum
        start = temp_start
        end = i
print(" Maximum Score = ", max_sum)
print(" Start Index = ", start)
print(" End Index = ", end)

'''
problem - 5
Maixmum product subarray

input:[2,3,-2,4]
output: 6         2*3

'''
arr = [2, 3, -2, 4]
max_product = arr[0]
start = 0
end = 0
for i in range(len(arr)):
    product = 1
    for j in range(i, len(arr)):
        product *= arr[j]
        if product > max_product:
            max_product = product
            start = i
            end = j
print("Maximum Product =", max_product)
print("Start Index =", start)
print("End Index =", end)
