'''
OOPS:object oriented programming(paradigm)

programs are organized using objects
objects contains:
1. data (variables)
2.behavious(functions/methods)

oop not only focuses on funtions but also real world entities

car--> object
student-->object

each object here:
will have properties and action 
            |              |
         variables       methods

earlier the programming was written withot OOPS:

1.difficult to manage the large level probleams
2.code duplication
3.less security
4. difficult maintenace


OOPs solve the above problems:
1.classes
2.objects
3.encapsulation
4.Inheritance
5.abstraction
6.polymorphism

'''
#procedural programming
# name="taslim"
# marks=30
# def display():
#     print(name,marks)
# display()

#OOP approach:

# class Student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
#     def display(self):
#         print(self.name,self.marks)
# #object
# s1=Student("taslim",90)
# s1.display()

#data+funtions-->
'''
advantages:
1.code reuasability
2.better organization--> modular and structure
3.security--> encapsulation
4.easy maintenence:update, debug
5.real world modelling
6.scalability:large applications

'''
'''
task:Create a class named as employee 
create two var company name and name_employee
create two methods to access name and company  
create two objects and access and var and methods

'''

# class Employee:
#     company_name = "Infoces"
#     def __init__(self, name_employee):
#         self.name_employee = name_employee
#     def name(self): 
#         print(self.name_employee)
#     def company(self):
#         print(Employee.company_name)
# e1 = Employee("Taslim")
# e2 = Employee("Sulthana")
# print(e1.name_employee)
# print(e2.name_employee)
# e1.name()
# e1.company()
# e2.name()
# e2.company()