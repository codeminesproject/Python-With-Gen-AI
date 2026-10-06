
"""
function is a collection of block of code which only executed when it is called



Type of functions:
1. Pre defined function
2. User defined function

1. Pre defined function
It is a type of function whose defination already known by interpreter

print(), input(), len(), sum(), min(), max()

2. User defined function:
It is a type of function user create as per requirement

Syntax:

def function_name():
    logic

def is a keyword used to define function

Category of functions:
1. Zero Parameterised Function
2. Parameterised Function
3. Function with return statement
"""

def multiplication():
    num_5 = 5
    num_6 = 6
    mul = num_5*num_6
    print("multiplication:",mul)

def subtraction():
    num_3 = 20
    num_4 = 30
    sub = num_3-num_4
    print("subtraction:",sub)

def addition():
    num_1 = 20
    num_2 = 30
    add = num_1+num_2
    print(f"addition of {num_1} and {num_2} is {add}")


# function calling
addition()
subtraction()
multiplication()


