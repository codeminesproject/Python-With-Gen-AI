
"""
Class: It is a collection of attributes and methods

attributes: variables declared inside a class
method: function declared inside a class

Syntax:

class classname:
    // body of class

class is a keyword used to declared class
classname can be anything but it should be supportable naming rules 

Class Name Declarating Rules
1. Class name always start from alpha characters or special character underscore _
2. Class name should not starts from number
3. Class name can be combination of alpha character or special character underscore _
4. Class name should not contains any special character except underscore _
5. Class name should not be a keywords

Object: it is a blueprint of class which is used to exposed properties of class outside the class

Syntax of object creation:
object_name = classname()

self parameter inside method is allow to access class method using object

"""

class Institute:
    def display(self):
        print("Welcome to CodeMines Computer")

    def message(self,name):
        print("Welcome:",name)

# create object of class Institute
obj = Institute()
obj.display()
obj.message("Sanket")

