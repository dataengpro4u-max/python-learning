#--------------------------------------------------------------------------------------------------------#
#                                            Function                                                          
# Def: A function is a reusable block of code that performs a specific task and runs only when it is called.   
# Why use functions?
# Code reusability
# Better readability
# Easy maintenance
# Modular programming                                      
#--------------------------------------------------------------------------------------------------------#


# # 1. Define Functions
# def my_function(x):
#     print('Hello from my function', x)
# my_function(10)
    

# # 2. Functions with Parameters:
# def greet(name):
#     #return f"Hello, {name}!"
#     print('Hello, ', name)

# greet("Prakash")
# #print(greet("Prakash"))

# # 3. Return Value From Function:
# def add(a,b):
#     return a + b

# result = add(5,4)
# print('Sum is: ', result)

#--------------------------------------------------------------------------------------------------------#
#                                       Types of Functions
# A. Built-in Functions  
# B. User-defined Functions  
# C. Lambda Function:      
#                                                  
# Def: A lambda function is a small, anonymous function in Python (doesn’t need a name). 
# It can have any number of arguments but only one expression  
#
#--------------------------------------------------------------------------------------------------------#

# A. Built-in Functions
# print(), len(), type(), range()

# B. User-defined Functions
# def greet(name):
#     #return f"Hello, {name}!"
#     print('Hello, ', name)

# greet("Prakash")


# C. lambda arguments: expression
# square = lambda x: x**2
# print(square(2))

# cube = lambda x: x**3
# print(cube(2))

# Function Arguments (Very Important)
#1️⃣ Positional Arguments

# def sub(a, b):
#     return a - b
# sub(5, 2)

# #2️⃣ Keyword Arguments
# sub(b=2, a=5)
# #print('Keyword Arguments Result', sub(b=2, a=5))


# # Default Arguments
# def greet(name="User"):
#     print(name)


# #4️⃣ Variable-length Arguments
# What is *args?
# -> Allows multiple positional arguments.
# *args collects multiple positional arguments into a tuple.

# def total(*args):
#     return sum(args)
# result = total(1, 2, 3,4,5,6)
# print(result)


# What is **kwargs?
# -> Accepts multiple keyword arguments.
# **kwargs allows the function to accept any number of keyword arguments.
# All keyword arguments are stored in a dictionary
# def info(**kwargs):
#     print(kwargs)

# info(name='Prakash', age=30) # output {'name': 'Prakash', 'age': 30}
# info(city='Pune', Role='Data Engineer', exp=5) #{'city': 'Pune', 'Role': 'Data Engineer', 'exp': 5}

# # How to Access Individual Values

# def info1(**kwargs):
#     print(kwargs['name'])

# info1(name='Prakash', age=30) # output Prakash

# Q: Real-World Use
# API parameter passing
# Dynamic configuration
# Flexible data pipelines

# def demo(*args, **kwargs):
#     print('Positional Arguments ', args)
#     print('Keyword Arguments', kwargs) 

# args 1. Accepts multiple positional arguments 2. Stored as tuple
# kwargs 1. Accepts multiple keyword arguments. 2. Stored as dictionary
# demo(10, 20, name = 'Prakash', role = 'Data Engineer')
# Output
# Positional Arguments  (10, 20) -> tuple
# Keyword Arguments {'name': 'Prakash', 'role': 'Data Engineer'}-> Dictionary

# IMPORTANT ORDER RULE (Interview Favorite)
# 1️⃣ Normal parameters
# 2️⃣ *args
# 3️⃣ **kwargs




#🔹 Return vs Print (Interview Trap) ->if there is no return statement → Python returns None by default
# def add1(a, b):
#     print(a + b)
# result1 = add1(1,1)
# print('add1', result1 )


# def add2(a, b):
#     return a + b

# result2 =add2(1,1)
# print('add2', result2)


#  Function Scope
# Local 
# Global
# Local variables override global variables inside functions.

# x = 10
# def show():
#     x = 5
#     print("Inside funtion:", x) # Local variable → only exists inside function

# show()
# print("Outside function:", x) #Global variable → unchanged

# Recursion
#Function calling itself.

# def fact(n):
#     if n==1:
#         return 1
#     return n  * fact(n-1)

# print(fact(5))

# Decorators
#-> A decorator is a function that modifies or extends another function’s behavior without changing its code.
# “Decorators wrap functions to extend functionality.”

# def my_decorators(func):
#     def wrapper():
#         print("Before Function")
#         func()
#         print("After Function")
#     return wrapper

# @my_decorators
# def greet():
#     print("Hello")
# greet()

# # What is a Closure?
# #A closure remembers variables from its outer function even after the outer function finishes.

# def outer(x):
#     def inner(y):
#         return x + y
#     return inner

# outer(5)
# add5 = outer(5)
# print(add5(3))
#8

#Mutable Default Argument Trap ⭐
# def add_item(item, lst=[]):
#     lst.append(item)
#     return lst

# print(add_item(1))
# print(add_item(2)) # [1,2] ❌ Unexpected


def add_item1(item, lst=None):
    if lst is None:
        lst = []
    lst.append(item)
    return lst

print(add_item1(1))
print(add_item1(2))


# Type Hints : Type hints specify expected data types for parameters and return values.

# def add(a: int, b: int)-> int: 
#     return a + b

# result = add(5,2)
# print(result)

# def total(nums: list[int])-> int:
#     return sum(nums)

# result = total([1,2,4])
# print(result)