'''
text = "apple banana pineapple
strawberry banana apple"
find the frequency of words
output:
{'apple':2,'banana':2,'pineapple':1,'strawberry':1}

'''
text = "apple banana pineapple strawberry banana apple"
words = text.split()
freq = {}
for word in words:
    if word in freq:
        freq[word] += 1
    else:
        freq[word] = 1
print(freq)

'''
#shallow copy:

'''
student = {
    "Name":"Manish",
    "RollNo":8
}
b = student.copy()
print(b)

student["RollNo"]=9
print(student)

print(b)

c = student
print(c)

student["RollNo"] =10
print(c)

#why dict is faster?

#Hashing --> dict stores data in hashtable 
#Time complexity:0(1)
# searching--> 0(1)
# insert,deleting-->0(1)

data = {
    "a":1,
    "a":2
}
print(data)

'''
create a dict with employee details
now add branch and phone num at a time
fetch all the key and values using loop 
make sure to copy before deleting any pair
pop the last added pair
print the pairs without deleting
addon:make the emloyee a nested dictionary with multiple employees
each employee has task with arr = [1,2,3]
now print key values using looping

'''
employee = {
    "employee1": {
        "name": "Darshan",
        "age": 21,
        "arr": [1, 2, 3]
    },
    "emp2": {
        "name": "sulthana",
        "age": 26,
        "arr": [1, 2, 3]
    }
}
employee["branch"] = "Hyderabad"
employee["phone"] = "9876543210"
print("After adding branch and phone:")
print(employee)
cpy = employee.copy()
print("\ncopied Dictionary:")
print(cpy)
print("\nKeys and Values:")
for key, value in employee.items():
    print(key, "->", value)
last_pair = employee.popitem()
print("\nPopped Pair:")
print(last_pair)
print("\nDictionary after popitem():")
print(employee)
print("\nPrinting pairs without deleting:")
for key, value in employee.items():
    print(key, "->", value)
print("\nEmployee Details:")
for emp_id, details in employee.items():
    if isinstance(details, dict):
        print("\nEmployee:", emp_id)
        for key, value in details.items():
            print(key, "->", value)


'''
group anagram:
input:["eat","tea","tan","ate","nat","bat"]
output:[[eat,tea,ate],[tan,nat],[bat]]
'''

words = ["eat", "tea", "tan", "ate", "nat", "bat"]
groups = {}
for word in words:
    key = "".join(sorted(word))
    if key in groups:
        groups[key].append(word)
    else:
        groups[key] = [word]
print(list(groups.values()))
'''
#problem:
Top k frequent elements
input[1,1,1,2,2,3]
k = 2
output [1,2]

'''
nums = [1, 1, 1, 2, 2, 3]
k = 2
freq = {}
for num in nums:
    if num in freq:
        freq[num] += 1
    else:
        freq[num] = 1
sorted_items = sorted(freq.items(), key=lambda x: x[1], reverse=True)
result = []
for i in range(k):
    result.append(sorted_items[i][0])
print(result)