
def addition(num_1,num_2):
    add = num_1 + num_2
    print("addition:",add)
    return add
    print("program completed")

def subtraction(num_1,num_2):
    sub = num_1 - num_2
    print("subtraction:",sub)

def greet(name):
    message = "Welcome "+name
    return message

add_result=addition(20,30)
subtraction(add_result,100)

message = greet("CodeMines")
print(message)