student = {
    "name":"Sulthana",
    "rollno":8,
    "age":21
}
print(student)

#2nd method
student1 = dict(name = "ramya",
               age = 21, branch = "CSE")
print(student1)

#3rd method
data = {}
print(data)
list = [10,20,30,40]
#       #0 1  2  3
#list[0]

print(student["name"])
print(student["age"])
'''
feature           list     dict
ordered           yes      no
access(indexing)  yes      keys no
arr[0]            yes      student["keys]

'''
employee = {}
employee["name"] = "Lokesh"
employee["age"] = 21

print(employee)

#delete the value
employee.pop("age")
print(employee)
#2nd method
del student["rollno"]
print(student)

#dictionary methods
#keys--> returns the keys
print(student.keys())

#values-->returns all the values
print(student.values())

#items-->returns all the items
print(student.items())

#access the elements
print(student.get("Branch"))
#none

#update--> to add multiple elements
print(student.update({"Branch":"CSE",'college':"CITY"}))

#popitem-->removes the last inserted item pair
print(student.popitem())

#looping on dictionary
for i in student:
    print(i)

#iterating on values
for value in student.values():
    print(value)

for key,value in student.items():
    print(key,value)

#nested dictionaries:dict inside dict
students = {
    "s1":{
        "Name":"Rajesh",
        "Branch":"AI"
    },
    "s2":{
        "Name":"Ravi",
        "Branch":"AIML"
    }
}
print(students["s1"]["Name"])

#can i store list inside the dict?
student = {
    "Name":"Harish",
    "Marks":[90,80,60,95]
}
print(student)

#can you store multiple dict in list

students = [
    {"Name":"Rajesh","Branch":"CSE"},
    {"Name":"Praful","Branch":"CSD"}
#1
]
students[0]["Name"]

#dictionary comprehension
#{key:value for variable in iterable}

squares = {x:x*x for x in range(1,11)}
print(squares)

#keys : Rules

'''
int
string
tuple
list-->no
dictionary--> no

student = {
    1."Manish",
    2."Roll":08,
    (1,2):
}
'''