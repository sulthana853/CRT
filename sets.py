'''
what is a set?
collection of unordered unique elements
set does not allow duplicates



why?
--> fast searching-->0(1)
--> duplicates removal
how to create a set?
numbers = {1,2,3,4,5}
print(numbers)
'''
numbers = {1,2,3,4,5}
print(numbers)

# numbers = {1,2,3,3,3,4,4,4,5}
# print(numbers)

num = [1,2,3,3,4,4,5]
unique = set(num)
print(unique)

#set is mutable
numbers.add(10)
print(num)
#1st way-->create
num = {1,2,3,4,5}
#2nd way-->
s = set([1,2,3,4,5])

#freq={} -->dict

#empty set
s = set()
s.add(1)
print(s)


#Multiple elements
s.update([])
print(s)


#discard:
s.discard(4)

'''
what is hashing ?
hashing will convert data into the unique hash values
python uses:
1.hash tables
2.hash functions
target = 10
set = {1,2,3,4,10}

unlike linear search
hash(10)
it directly jumps to location
search,insert,delete--> 0(1)

set operations:

1.union
2.Intersection
3.Difference

'''

a = {1,2,3,4}
b = {5,6,7,8}

print(a|b)
print(a&b)
print(a-b)

#subset and superset

a = {1,2}
b = {1,2,3,4}
print(a.issubset(b))
print(b.issuperset(a))

#frozenset : immutable version of set
#cannot add
#cannot del
# cannot update
#  
fs = frozenset([1,2,3,4])
print(fs)


'''
feature list tuple dictionary set

Task:
create a list with squares of numbers
convert the list with
squares of a number to set
Try to repeat the squares two times
add the multiples of 2 to the same
set at asingle time
seperate the set with 2 diff sets
multiples of 2
squares
now perform all the set operations on both 
'''

squares = [1, 4, 9, 16, 25]
squares = squares + squares
squares_set = set(squares)
multiples_set = {2, 4, 6, 8, 10}
print(squares_set)
print(multiples_set)
print(squares_set | multiples_set)
print(squares_set & multiples_set)
print(squares_set - multiples_set)
print(multiples_set - squares_set)
print(squares_set ^ multiples_set)

'''
find the longest consecutive sequence
input:[100,4,200,1,3,2]
output[4] 1,2,3,4
'''
arr = [100, 4, 200, 1, 3, 2]
s = set(arr)
longest = []
for num in s:
    if num - 1 not in s:      
        current = []
        while num in s:
            current.append(num)
            num += 1
        if len(current) > len(longest):
            longest = current
print("Length:", len(longest))
print("Sequence:", longest)