
# prepare dynamic list with for loop

size = int(input("Please enter size of list: "))

list_var = []

for i in range(0,size):
    type = int(input("Press 1 for int, 2 for float and anything for string: "))
    if type==1:
        val = int(input("Please enter int value: "))
    elif type==2:
        val = float(input("Please enter float value: "))
    else:
        val = input("Please enter string value: ")
    list_var.append(val)

print(list_var)