"""
Local & Global Variable

Local Variable:
- It is a variable declared inside a function and local variables are
not accessible outside function

Global Variable:
- Variable declared at program level is called as global variable and it is accessble across program
"""

def displayMessage():
    message = "Welcome to CodeMines Computer"
    print(message)
    print(name)

def greet():
    # change value of variable name
    global name
    name = "CodeMines Computer institute"
    print("greet(): value of variable name:",name)
    

name = "CodeMines"
displayMessage()
greet()

print("value of variable name:",name)

# print(message) <- not accessible. local variable








