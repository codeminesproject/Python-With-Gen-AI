
"""
Attributes: variables inside a class is called attributes

Type of attributes:
1. Global Attribute
2. Local attribute

Global Attribute - attributes declared at class level
Local Attribute - attributes declared inside method of class

"""

class Institute:

    name = "CodeMines Computer Institute"

    def display(self):
        print("Welcome to CodeMines Computer")

    def greet(self):
        print("Welcome:",self.name)

    def addition(self):
        num_1 = 100
        num_2 = 200
        add = num_1 + num_2
        print("Addition:",add)

obj = Institute()
print("value of name variable:",obj.name)

obj.addition()
obj.greet()

obj1 = Institute()
obj1.greet()

obj2 = Institute()
obj2.display()