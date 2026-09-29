
list_var = []

while True:
    type = int(input("Press 1 for int, 2 for float and anything for string: "))
    if type==1:
        val = int(input("Please enter int value: "))
    elif type==2:
        val = float(input("Please enter float value: "))
    else:
        val = input("Please enter string value: ")
    if val not in list_var:
        list_var.append(val)
    else:
        print("value already present")

    isContinue = input("Press y to continue: ")
    if isContinue!="y":
        break

print(list_var)