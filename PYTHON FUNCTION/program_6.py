"""
*args: arguments in python
"""

def addition(*args):
    print("no of parameters:",len(args))
    add = 0
    for val in args:
        add += val 
    print("addition:",add)

addition(20,30)

addition(67,43,55,88,99,12,34,54,67,89)

