
def addition(*args):
    add=0
    for val in args:
        add += val
    return add

def subtraction(*args):
    sub=0
    for val in args:
        sub -= val
    return sub

def multiplication(*args):
    mul=1
    for val in args:
        mul *= val
    return mul

def calculator(num_1,num_2,num_3):
    selection = int(input("Press 1 for addition, 2 for subtraction, 3 for Multiplication: "))
    if selection==1:
        result = addition(num_1,num_2,num_3)
    elif selection==2:
        result = subtraction(num_1,num_2,num_3)
    elif selection==3:
        result = multiplication(num_1,num_2,num_3)
    else:
        result="Invalid Selection"
    print("Result",result)

calculator(23,66,11)