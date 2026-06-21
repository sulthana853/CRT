'''
 What is inheritence?
 A mechanism where one class acquires properties and methods of another class

 simple understanding:
 a child class can use
 variables
 methods
 of parent class without
 rewriting the code

 Example:
 vehicles:
 car,bike,bus

 All vehicles have
 start(),stop()
 No need to repeated code

 Write code once
 |
 use num of times

 Advantages or why?
 1.Code reusability
 2.Reducing the code duplication
 3.Better organization
 4.Easy Maintenance

 Terms:"
 parent: Base or super class
 Child: sub classderived

         parent
            |
          child


'''
#syntax:
class parent:
    pass

class child(parent):
    pass

#Basic example:
class Animal:
    def eat(self):
        print("Animal is eating")
#child class
class Dog(Animal):
    pass
d1 = Dog()
d1.eat()

'''

'''

#No inheritance
class Dog:
    def eat(self):
        print("eating")
class cat:
    def eat(self):
        print("eating")
#with inheritance
class Animal:
    def eat(self):
        print("eating")



#accessing the parent variables
class person:
    def __init__(self):
        self.name = "Glory"
class student(person):
    pass

s1 = student()
print(s1.name)
'''
Types of inheritance in python 
1.single inheritance
2.Multiple inheritance
3.multi level inheritance
4.Hierarchial inheritance
5.Hybrid inheritance

'''
#Example
class Animal:
    print("eating")
    class Dog(Animal):
        def bark(self):
            print("Barking")
d1 = Dog()
d1.eat()


'''
Multiple Inheritance:
one child class inherits
from multiple parents
'''
#example
class father:
    def money(self):
        print("Fathers money")
class mother:
    def gold(self):
        print("Mothers gold")
class child(father,mother):
    pass
c1 = child()
c1.gold()
c1.money()

'''
#Multilevel Inheritance

inheritance chain of multiple level
             grandparent
                  |
                parent
                  |
                child
'''
class grandparent:
    def house(self):
        print("Grand parent house")
class parent(grandparent):
    def car(self):
        print("parents car")
class child(parent):
    def bike(self):
        print("child's bike")
c1 = child()
c1.house()
c1.car()
c1.bike()

'''


Multple child class
inherit from one parent

             parent
            /      \
        child 1    child 2

'''
class Animal:
    def eat(self):
        print("Eating")
class Dog:
    def bark(self):
        print("Barking")
class cat:
    def meow(self):
        print("meow")
'''
#5. hybrid inheritance:
- hierarichal and multiple

             A
           /  \
          B    C
           \   /
             D

'''
class A:
    def show_a(self):
        print("Class A")
class B(A):
    def show_b(self):
        print("Class B")
class C(A):
    def show_c(self):
        print("Class C")
class D(B,C):
    def show_d(self):
        print("Class D")
d1 = D()
d1.show_a()
d1.show_b()
d1.show_c()
d1.show_d()

#CHECK INHERITANCE
class Animal:
    pass
class Dog:
    pass
c1 = Dog()
print(isinstance(c1,Dog))
print(issubclass(Dog,Animal))

'''
1.create a parent classs animalwith method sound()
that should print 
animal makes sound
create a child class dog()
that inherits the animal
create object of dog and call inherited sound()
'''

class Animal:
    def sound(self):
        print("Animal makes sound")
class Dog(Animal):
    pass
d = Dog()
d.sound()

'''
student and college
create a parent class college
class var--> college name
create a child class student with 
instance var-->student_name

display:
college_name
2.student_name
'''

class College:
    college_name = "CITY"
class Student(College):
    def __init__(self, student_name):
        self.student_name = student_name   
    def display(self):
        print(self.college_name)
        print(self.student_name)
s1 = Student("Darshan")
s1.display()
'''
problem 3
create:
vehicle class with method start()
car class inheriting vehicle
sportscar class inheriting the car
add method:
speed()
inside the sports car:
call:
start()


'''
class Vehicle:
    def start(self):
        print("Vehicle started")
class Car(Vehicle):
    pass
class SportsCar(Car):
    def speed(self):
        print("Sports car is running at high speed")
s = SportsCar()
s.start()
s.speed()

'''
employee skill system
create :
class programmer with method coding()
class designer with method designing()

create a child class employee inheriting
both classes
call both methods using employee objects
'''
class Programmer:
    def coding(self):
        print("Employee is coding")
class Designer:
    def designing(self):
        print("Employee is designing")
class Employee(Programmer, Designer):
    pass
e = Employee()
e.coding()
e.designing()
'''
Employee Bonus Mgmt
A company wants to calc
yearly bonuses for 
different types of employees 

create a base class Employee:
with:
name , salary 
create method:
calculate bonus()

then create two child classes 
developer
Bonus = 20% of salary 
manager 
Bonus = 35% of salary 
write a program to:
1.Take employee details as input
2.create objects based on employee type
3.Display:
employee name 
role
Bonus amount 

input format:
role,name,salary

output format:
Name:<name>
Role:<role>
Bonus:<bonus>

Sample:
3
Developer Rahu1 50000
Manager   Sneha 80000
Developer Arjun 60000

output:
Name:Rahul
Role:Developer
Bonus:10000.00
'''

# class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary
#     def calculate_bonus(self):
#         return 0
# class Developer(Employee):
#     def calculate_bonus(self):
#         return self.salary * 0.20
# class Manager(Employee):
#     def calculate_bonus(self):
#         return self.salary * 0.35 
# n = int(input())
# for _ in range(n):
#     role, name, salary = input().split()
#     salary = float(salary)
#     if role == "Developer":
#         emp = Developer(name, salary)
#     elif role == "Manager":
#         emp = Manager(name, salary)
# print(f"Name:{emp.name}")
# print(f"Role:{role}")
# print(f"Bonus:{emp.calculate_bonus():.2f}")
'''

Online course Access System
An online learning platform provides 
different levels of course access
create a parent class Course: with
-> Student_name 
create a method:
access_level():
Then create two child classes 
->FreeCourse
Access Level = "Limited Access"
->Premium Course 
Acess Level = "Full ACcess"
write a program:
1.Accept student details 
2.Create objects using inheritance 
3.Print Student access information

input:course_type,student_name

sample:
4
Free Amit
Premium Neha
Free Rohan
Premium Rakesh

output:
Student:Amit
Course_type:Free
Access:Limited Access

'''


class Course:
    def __init__(self, student_name):
        self.student_name = student_name
    def access_level(self):
        return "No Access"
class FreeCourse(Course):
    def access_level(self):
        return "Limited Access"
class PremiumCourse(Course):
    def access_level(self):
        return "Full Access"
n = int(input())
students = []
for _ in range(n):
    course_type, student_name = input().split()
    if course_type == "Free":
        obj = FreeCourse(student_name)
    elif course_type == "Premium":
        obj = PremiumCourse(student_name)
        students.append((course_type,student_name))
    else:
        print("Invalid Course Type")
        continue
    print("Student:", obj.student_name)
    print("Course_type:", course_type)
    print("Access:", obj.access_level())