'''
constructor:__init__()
special method 
it is automatically called when an onject is created

used:initializing the object data

'''
class student:
    def __init__(self):
        print("constructor is called")
s1 = student()


'''
student()
|
object created 
|
__init__ automatically called

if no constructor 
manually assign the value

if yes
automatic initialization

'''
# class student:
#     pass
# s1 = student()
# s1.name = "manish"
# s1.branch = "CSE"

#Example with constructor
class student:
    def __init__(self):
        self.name = "manish"
        self.age = 21
obj1 = student()
print(obj1.name)
print(obj1.age)
'''
self--> curent object(obj1)
self-->obj1

#constructor with parameters

'''
class student:
    def __init__(self,name,age):
        self.name = name
        self.age = age

obj2 = student("Manish",28)
print(obj2.name)
print(obj2.age)
'''
step by step 
1.object memory allocated
2.__init__ is called automatically                                         ###self is aconvetion
3.self points to object
4.variables initialiazed
5.object returned

#default constructor
    def __init__(self):
        print("Default constructor)

t = Test() 

#parameterized constructor
class Test:
    def __init__(self,x):
        self.x = 100
t = Test()    


constructor            |            normal method
called automatically                manually called
fixed name:__init__                 any name
used for initialization             used for operations
executes during object creation     executes 

'''
class student:
    def __init__(self):
        print("constructor")

#normal method
    def display(self):
        print("normal method")
c1 = student()
c1.display()

'''
Instance variables:

variables that belong to an object
seperate copy created for every objecct


they store:
  object-specific data
  each object stores its own data

'''
class student :
    def __init__(self,name,marks):
        #instance variables
        self.name = name
        self.marks = marks
s1 = student("Manish",98)
s2 = student("Rajesh",99)
print(s1.marks)
print(s2.marks)

'''
#objects do not share instance variables
'''

#Instance methods
class student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks

#instance method
    def display(self):
        print(self.name)
        print(self.marks)
s1 = student("sulthana",100)
s1.display()

'''
#Dynamic object properties 
adding the variables dynamically
'''
class student:
    pass
s1 = student()
s1.name = "Manish"
s1.age = 21
print(s1.name)
print(s1.age)

'''
class variables:
shared among all the objects
'''
class student:
    college_name = "CITY"
    def __init__(self,branch):
        #instance variable
        self.branch = branch   # X local variable
        #won't creates object data
#normal method
def display(self):
    print(self.college_name)
#instance method
s1 = student("cse")
s2 = student("CSD")
print(s1.college_name)
print(s1.branch)

'''
self:refers to current object
           or
reference variable pointing to cureent object 
'''
# class student:
#     def display(self):
#         print("Hello")
# s1 = student
# s1.display()
'''
s1.display(s1)
    |
    student.display(s1)
    |
    self-s1(self points to s1)
'''
class student:
    def show(self):
        print(self)
s1 = student()
s2 = student()
print(s1)
print(s2)
s1.show()
'''
student class
--------------
college = CITY    #stored in class memory
--------------
  |        |
  s1       s2
class eployee:
    company = "google"
    def display(self):
        print(self.company)
e = employee()
Two ways access:
print(e.company)

#no object use
print(employee.company)
  
'''
'''
#class methods:
work with class variables
operates on class level data

@class method - decorator
'''
#basic method for class method

class student:
    college = "CITY"

    @classmethod
    def show_college(cls):
        print(cls.college)

student.show_college()
'''
@classmethod:
decorator which tells python :
this method belongs to class not object

self--> current 
cls-->

'''
#task:create a class named as employee
#create one class variable
#use @classmethod to apply
#on method company_name
#using multiple objects

class employee:
    company = "infosys"
    @classmethod
    def company_name(cls):
        print("copany name:",cls.company)
e1=employee()
e2=employee()
e1.company_name()
e2.company_name()
'''

#difference between instance method and class method
instance method                 class method
works on the object             works on class data
uses self                       cls - current class
need object                     directly using class
access the instance var         access class var


'''
class student:
    college = "CITY"

    #instance method:refers object
    def instance_method(self):
        print("Instance method")
    #class method:refers class
    @classmethod
    def class_method(cls):
        print("class method")

'''
#static method:
does not uses:object,class

They are:
utility/helper methods

not uses either:
self,cls -->

Example:
add()
multiply()

@staticethod-->decorator

'''

#static method example:
class calculator:
    @staticmethod   #helper method
    def add(a,b):
        return a+b
    
print(calculator.add(10,20))
#independent metgod 
#logically belongs to class 
#no data required from class

class message:
    @staticmethod
    def greet():
        print("hello students")
print(message.greet())

#task:create a class named as student
#create constructor
#class variable
#instance variables
#instance methid
#class method
#static method

class Student:
    college = "CITY"   
    def __init__(self, name):
        self.name = name   
    def show(self):   
        print(self.name)
    @classmethod    
    def college_name(cls):   
        print(cls.college)
    @staticmethod
    def greet():   
        print("Hi")
s = Student("sulthana")
s.show()
Student.college_name()
Student.greet()