# # '''
# # what is encapsulation?
# # Binding data and methods together into a single unit
# # and:
# # restricting direct access to data 

# # Encapsulation protects the data from
# # 1.unathorized access
# # 2.accidental modifications

# # similarly in OOPS:
# # data is hidden inside the class accesed using methods

# # key-idea
# # data+methods
# #      |
# # combined into a single unit
# #      |
# # controlled access

# # Features of encapsulation:
# # 1.security
# # 2.data hiding
# # 3.Better maintainance
# # 5.Better organization
# # '''

# # #Encapsulation:
# # class bank:
# #     def __init__(self):
# #         self.balance = 10000

# #     def deposit(self,amount):
# #         self.balance += amount

# #     def show_balance(self):
# #         print(self.balance)

# # b1=bank()
# # b1.deposit(5000)
# # b1.show_balance()

# # #data hiding
# # #restricting 
# # '''
# # Goal:prevent the data modifications
# # misuse of data
# # Access modifiers in python:
# # 1. public(default)
# # 2. protected:_
# # 3. private:__

# # '''
# # #1.Public:members cann be accesebile from anywhere
# # #default access in python

# # class student:
# #     def __init__(self):
# #         self.name = "sulthana" 
# # s1 = student()
# # print(s1.name)
# # '''
# # Accessed anywhere
# # No restriction
# # Default behaviour

# # '''
# # #proteccted:_single_underscore
# # #should not be accessed directly outside the class

# # class student:
# #     def __init__(self):
# #         self._marks = 90
# # s1 = student()
# # print(s1._marks)
# # '''
# # python protected members are not exactly protected
# # _marks:protected by convention

# # please do not access it directly

# # where to use?
# # !.During inheritance
# # 2.for internal usage

# # '''

# # '''
# # Private:__ double underscore
# # used for: strong data hiding

# # '''

# # # class student:
# # #     def __init__(self):
# # #         self.__marks = 90
# # # s1 = student()
# # # print(s1.__marks)

# # #Name Mangling
# # # __marks
# # #
# # # _student_marks
# # '''
# # prevents:
# # accidental direct access
# # accidental overridng

# # '''
# # #can I access private var inside the class

# # class student:
# #     def __init__(self):
# #         self.__marks = 90

# #     def show(self):
# #         print(self.__marks)
# # s1 = student()
# # s1.show()    #accessed within the same class

# # #try to access using name mangling

# # class student:
# #     def __init__(self):
# #         self.__marks = 90

# #     def show(self):
# #         print(self.__marks)
# # s1 = student()
# # print(s1._student__marks)    
 
# # '''
# # self.__marks
# #     |
# # pyhton will convert
# #     |
# # self._student__marks

# # '''
# # '''
# # Access modifiers   |  syntax      | Accessible outside
# # !.public              variable        yes
# # 2.protected           _variable       yes
# # 3.private            __variable       no directly

# # #task:
# # create class named "Bank account"
# # #balance -->private
# # #deposit
# # #withdraw amount
# # #check for balance
# # #print balance using name mangling

# # '''
# # class BankAccount:
# #     def __init__(self):
# #         self.__balance = 1000
# #     def deposit(self, amount):
# #         self.__balance += amount
# #     def withdraw(self, amount):
# #         if amount <= self.__balance:
# #             self.__balance -= amount
# #         else:
# #             print("Insufficient Balance")
# #     def check_balance(self):
# #         print("Balance =", self.__balance)
# # b1 = BankAccount()
# # b1.deposit(500)
# # b1.withdraw(200)
# # b1.check_balance()
# # print(b1._BankAccount__balance)

# # #within the same classs

# # class BankAccount:
# #     def __init__(self):
# #         self.__balance = 1000
# #     def deposit(self, amount):
# #         self.__balance += amount
# #     def withdraw(self, amount):
# #         self.__balance -= amount
# #     def show_balance(self):
# #         print("Balance =", self.__balance)   # Access within the same class
# # b1 = BankAccount()
# # b1.deposit(500)
# # b1.withdraw(200)
# # b1.show_balance()

# # '''
# # Getters and setters:
# # getters--> read the data
# # setters--> modify/update the data

# # #why use?
# # student.marks = 90
# # No validation

# # '''
# # #without getters and setters
# # class student:
# #     def __init__(self):
# #         self.marks = 90
# # s1 = student()
# # s1.marks = -50  #accepted
# # print(s1.marks)

# # #using getters and setters
# # class student:
# #     def __init__(self):
# #         self.__marks = 90
# #     #getter method
# #     def get_marks(self):
# #         return self.__marks
# #     #setter method
# #     def set_marks(self,value):
# #         if value >=0:
# #             self.__marks = value
# #         else:
# #             print("Invalid marks")
# # b1 = student()
# # print(b1.get_marks())
# # b1.set_marks(-95)
# # print(b1.get_marks())
# # '''
# # #Task:
# # create a class named bankacoount
# # create getter for returning balance
# # create a setter for updating balance
# # amount>=0
# # '''
# # class BankAccount:
# #     def __init__(self, balance):
# #         self.__balance = balance
# #     def get_balance(self):
# #         return self.__balance
# #     def set_balance(self, amount):
# #         if amount >= 0:
# #             self.__balance = amount
# #         else:
# #             print("Balance cannot be negative")
# # b1 = BankAccount(1000)
# # print(b1.get_balance())  
# # b1.set_balance(2000)    
# # print(b1.get_balance())
# # b1.set_balance(-500)

# # '''
# # Create a class student:
# # Requirements:
# # private var--> __marks
# # method set_marks(marks)
# # method get_marks(marks)

# # rules:
# # marks must be btw 0-100
# # otherwise print invalid marks

# # Example:Input[85]-->

# # '''

# # class Student:
# #     def __init__(self):
# #         self.__marks = 0
# #     def set_marks(self, marks):
# #         if 0 <= marks <= 100:
# #             self.__marks = marks
# #         else:
# #             print("Invalid Marks")
# #     def get_marks(self):
# #         return self.__marks
# # s1 = Student()
# # s1.set_marks(92)
# # print(s1.get_marks())
# # s1.set_marks(100)



# '''
# Employee salary manager 
# create a class named as Employee
# requirements:
# 1.private var- __salary
# 2.salary should not be < 15000
# 3.method increase_salary(percent)

# if valid:
# invalid salary

# input:20000
# pecentage:10
# output:22000
# '''
# class Employee:
#     def __init__(self, salary):
#         if salary >= 15000:
#             self.__salary = salary
#         else:
#             print("Invalid salary")
#             self.__salary = 0
#     def increase_salary(self, percent):
#         if self.__salary > 0:
#             self.__salary += self.__salary * percent / 100
#             print(int(self.__salary))
# salary = int(input())
# percent = int(input())
# e = Employee(salary)
# e.increase_salary(percent)

# '''
# password manager:
# create a class passwordmanager
# 1.minimum 8 characters
# 2.one uppercase
# 3.one lowercase
# 4.one digit

# if invalid
# weak password
# else:
# password set successfully

# '''
# class PasswordManager:
#     def __init__(self, password):
#         self.password = password
#     def validate_password(self):
#         if (len(self.password) >= 8 and
#             any(c.isupper() for c in self.password) and
#             any(c.islower() for c in self.password) and
#             any(c.isdigit() for c in self.password)):
#             print("Password set successfully")
#         else:
#             print("Weak password")
# pwd = input()
# p = PasswordManager(pwd)
# p.validate_password()

# '''
# problem-4
# E-commerce shopping cart
# create a class shoppingcart
# Features:
# 1.private var-__total
# 2.add items
# 3.remove the items
# 4.apply discount

# Rules:
# 1.Total should never become zero
# 2.discount only if total>1000
# Methods:
# 1.add_item(price)
# 2.remove_item(price)
# 3.apply_discount(percent)
# 4.get_total()

# '''

# class ShoppingCart:
#     def __init__(self):
#         self.__total = 0
#     def add_item(self, price):
#         self.__total += price
#     def remove_item(self, price):
#         if self.__total - price > 0:
#             self.__total -= price
#         else:
#             print("Total should never become zero")
#     def apply_discount(self, percent):
#         if self.__total > 1000:
#             self.__total -= self.__total * percent / 100
#         else:
#             print("Discount not applicable")
#     def get_total(self):
#         print("Total:", int(self.__total))
# cart = ShoppingCart()
# cart.add_item(1500)
# cart.remove_item(200)
# cart.apply_discount(10)
# cart.get_total() 

''' 
a university should
accept results processing:
the program should accept:
1.marks of 5 subjects
2.raise exception
if
1.marks are negative
2.marks exceed 100
3.non-numeric input
4.calculate average and grade
rules:
avg>=75 -->distinction
avg>=60 -->first class
avg>=40 -->pass


'''
class InvalidMarksError(Exception): pass
try:
    m=[]
    for _ in range(5):
        x=float(input())
        if x<0: raise InvalidMarksError("Marks cannot be negative")
        if x>100: raise InvalidMarksError("Marks cannot exceed 100")
        m.append(x)
    avg=sum(m)/5
    if avg>=75: g="Distinction"
    elif avg>=60: g="First Class"
    elif avg>=40: g="Pass"
    else: g="Fail"
    print("Average =",avg)
    print("Grade =",g)
except ValueError:
    print("Non-Numeric input")
except InvalidMarksError as e:
    print(e)

'''

the system should accept:
1. product stack
2. payment status
3. delivery address
raise excepion if :
1. stock unavailable
2. payment failerd
3. address is empty
if all validation pass:
print("order successfully placed")


'''
'''

The system should accept:
1. Product stock
2. Payment status
3. Delivery address
raise exception if:
1. Stock unavailable
2. Payment failed
3. Address empty
if all validation pass:

'''
'''
class outofStock Error
class order:
    def __init__(self,stock,payment_status,address):
        self.stock = stock
        self.payment_status = payment_status
        self.address = address
    def place_order(self):
        try:
            if self.stocl <=0:
'''
