
def addition(num_1,num_2=0,num_3=0,num_4=0):
    add = num_1 + num_2 + num_3 + num_4
    print("addition:",add)

def greet(name="Guest"):
    print("Welcome",name)


addition(20,30)
addition(40,30,50)
addition(200,300,400,500)

greet()
greet("CodeMines")