# #Let's write our first program
# try:
#     num = int(input("Enter a number:"))
#     print(10/num)
# except ZeroDivisionError:
#     print("cannot divide with Zero")
# except ValueError:
#     print("input should not be a string")

# '''
# common python exceptions:
# !.ZeroDivisionError --> Divide with 0
# 2.ValueError --> Invalid input
# 3.Typeerror --> Wrong datatype
# 4.IndexError --> Invalid Index
# 5.KeyError --> Invalid dictionary
# 6.FileNotFoundError --> File missing
# 7.Attribute Error --> Invalid Attribute
# 8.NameError --> Variable is not defined

# '''
# #Example:
# try:
#     list = [10,20,30]
#     index = int(input("Enter the index:"))
#     print(list[index])

# except IndexError:
#     print("Index out of range")

# except ValueError:
#     print("please enter integer")
# else:
#     print("No exception occured") 

# #Else: if no exception occurs
# '''
# try:
#     code
# except:
#     handling
# else:
#     success block

# ''' 
# #another example:
# try: 
#     num = int(input("Enter number:"))
#     result = 100/num
# except ZeroDivisionError:
#     print("Zero")
# else:
#     print(result)

# #finally 
# '''
# finally block executes always used for:
# !.closing files
# 2.closing database connections 
# 3.cleanup activities

# '''
# try:
#     code
# except:
#     handling
# finally:

#Task:

'''
class nomanchuriaError(Exception):
    pass
def eat_manchuria(pieces):
    if pieces == 1:
        raise nomanchuriaError("NO manchuria")
    print("Tasty Manchuria")
try:
    eat_manchuria(0)
except nomanchuriaError as e:
    print(e)
    

#Generic Exceptions:
try:
    print(10/0)
except Exception as e:
    print(e)

'''
'''
Accept account balance 
nd withdrawl amount
Raise Exception if:
1.withdrawl amount is -ve
2.withdrawl amount exceeds daily
limit of 25000
4.display remaining balance
if transaction  successful

'''
class WithdrawalError(Exception):
    pass
balance = float(input("Enter account balance: "))
withdraw_amount = float(input("Enter withdrawal amount: "))
try:
    if withdraw_amount < 0:
        raise WithdrawalError("Withdrawal amount cannot be negative!")
    if withdraw_amount > 25000:
        raise WithdrawalError("Daily withdrawal limit is ₹25000!")
    if withdraw_amount > balance:
        raise WithdrawalError("Insufficient balance!")
    remaining_balance = balance - withdraw_amount
    print("Transaction Successful")
    print("Remaining Balance = ₹", remaining_balance)
except WithdrawalError as e:
    print("Error:", e)


#run timepolymorphism
# ---> method overriding
'''
what is polymorphism?
poly---> many
morphism---> forms
same methods/operators will behave differenty

example:
print(5+3) #8
print("hello"+"world") #helloworld

same operator
      |
but diff behaviours

types of polymorphism
1. compile time polymorphism
2. run time polymorphism

compile time---- method overloding
   # no method overloding in python

Method overloading:
same method names 
       +
 diff parameters

   *args---> variable length arguments 
   #java ---> add(int,int)
        ---> add(int,int,int)  
   
   python approach:
   class Calculator:
      def add(self,a,b,c=0):
          print(a+b+c)
c1=Calculator
c1.add(10,20)
c1.add(10,20,30)

   '''
class Calucalator:
      def add(self,a,b,c=0):
         print(a+b+c)
c1=Calucalator()
c1.add(10,20)
c1.add(10,20,30)