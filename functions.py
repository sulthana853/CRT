'''
what is funtion?
function is a block of reusable code. 


why funtion?
1.avoid repetition
2.improves readability
3.easy debug
4.modular programming

# funtion definition
def funtion_name(parameters):
"""Doc strings"""
 statements
 return value

 def--> keyword
 funtion_name--> identifiers
 parameters--> input of the funtion
 return--> output

 #function calling:Executing the code

 function_name()


 '''
#creation of function

def hello():
    print("Hello world")

#call the funnction
hello()

'''
Functions are 2 types:

-->Built In functions
-->User defined functions

parameters-> variables passed during 
the function definition

'''

def add(a,b):   #a,b are parameters
    print( a + b )

#calling the function
add(10,20)      #10,20 are arguments


#arguments:values passed during function call

#Types of arguments
# 1.Positional argumnets
#2.Keyword arguments
#3.Default arguments

def sub(a,b):
    return a-b
sub(b=5,a=10)  #no order
#Example:
def multiply(a,b):
    return a*b
#call the function
multiply(2,3)

#exmple for keyword args

def sub(a,b):
    return a-b
sub(b=5,a=10)  #no order

#Task :create a function to calculate simple interest using positional args
def simple_interest(principal, time, rate):
    si = (principal * time * rate) / 100
    return si
result = simple_interest(1000, 5, 2)
print("Simple Interest =", result)

'''
task:create a function to calculate squares by default parameters
'''
def square(a,b=2):
    return a ** b
print(square(10))      
'''
#variable length

'''
def total(*args):
    print(args)
    print(sum(args))

    total(10,20,30,40)

#task : create a function to find sum of any number of values

def find_sum(*nums):
    return sum(nums)
print(find_sum(10,20,30))
print(find_sum(1,2,3,4,5))
#keyword arguments-->kwargs

def student_details(**kwargs):
    print(kwargs)

student_details(name = "Rajesh",branch = "CSE",roll = "09")

def employee_details(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)
employee_details(
    name="Darshan",
    age=20,
    salary=50000,
    department="IT"
)


def details(*args,**kwargs):
    print("Args:",args)
    print("Kwargs:",kwargs)
details(10,20,30,name="Hansika",dept="AI")

'''
return statement: send the value back to caller

def add(a,b):
return(a+b)

result = add(10,20)
print(result)
print statemennt    |    return
  cannot reuse              can reuse
  display the output        send the value back to caller

'''
#task:create a function that returns
#1. min , 2.max , 3.avg of the numbers

def stats(*nums):
    return min(nums),max(nums),sum(nums)/len(nums)
mn,mx,avg=stats(10,20,30,40,50)
print(mn)
print(mx)
print(avg)

'''
#function doc strings
what function does 
2.parameters
3.return value

'''
def add(a,b):
    """ This functin adds two numbers and returns result"""
    return a + b
print(add.__doc__)
print(help(add))

#Task  write a docstring for 
#the simple interest program
def simple_interest(p, r, t):
    """
    Returns the simple interest using the formula:
    SI = (P × R × T) / 100
    """
    return (p * r * t) / 100
'''
variable scope:
variables declared inside the function 
#1.Local scope:
variables declared inside the function


'''
def test():
    x = 100
    print(x)

#Global scope: outside the function

test()


x = 200
def show():
    print(x)
show()

#accessing the local var outside the function
x = 0

def update():
    global x
    x = x+5
update()
print(x)

'''
Task: create a function bank_transaction()
which accepts:
1.account holder
2.balance
3.transaction_type(deposit/withdraw)
4.amount


use:
default arguments
return statement
global balance

'''
balance = 2500
def bank_transaction(name="Darshan", transaction="deposit", amount=0):
    global balance
    if transaction == "deposit":
        balance += amount
    elif transaction == "withdraw":
        balance -= amount
    return balance
print(bank_transaction("Darshan", "deposit", 500))
print(bank_transaction("Darshan", "withdraw", 200))

#Task : write a normal function to square of num convert the 

#Task:Given with a list with frnds names
#filter the names letter starting with A
#use filter with lambda
friends = ["Darshan", "Taslim", "Ravi", "Hansika", "Kiran", "Arun"]
result = list(filter(lambda name: name.startswith("D"), friends))
print(result)