
list_var = [54,11,89,54]

print("value of list:",list_var)
print("no of values in a list:",len(list_var))

print("----------------------------------------------------")

for i in range(0,len(list_var)):
    print(f"value at {i} position is {list_var[i]}")

print("----- add 101 in a list ----------")

list_var.append(101)

for i in range(0,len(list_var)):
    print(f"value at {i} position is {list_var[i]}")


print("----- add 202 at 2nd position in a list ----------")

list_var.insert(2,202)

for i in range(0,len(list_var)):
    print(f"value at {i} position is {list_var[i]}")