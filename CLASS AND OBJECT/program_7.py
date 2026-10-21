
"""
Constructor: it is a special type of function which automatically called when object of class created

Type of constructor:
1. zero parameterised constructor
2. parameterised constructor

"""

class Institute:

    def __init__(self):
        print("Constructor called")

    def about(self):
        print("Welcome to CodeMines Computer")


obj = Institute()