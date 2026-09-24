list_var = [54,11,89,54,101,202,303,33]

print("value of list:",list_var)
print("no of values in a list:",len(list_var))

print("----------------------------------------------------")

for i in range(0,len(list_var)):
    print(f"value at {i} position is {list_var[i]}")

print("------- remove last value from list -------")

list_var.pop()

for i in range(0,len(list_var)):
    print(f"value at {i} position is {list_var[i]}")

print("------- remove value at 2nd position from list -------")

list_var.pop(2)

for i in range(0,len(list_var)):
    print(f"value at {i} position is {list_var[i]}")

print("------- remove value 101 from list -------")

list_var.remove(101)

for i in range(0,len(list_var)):
    print(f"value at {i} position is {list_var[i]}")

print("------- remove all values from list ----------")

list_var.clear()

print("values of list:",list_var)
print("no of values in a list:",len(list_var))
