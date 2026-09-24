
list_var = [54,11,89,54,101,202,303,33]

print("value of list:",list_var)
print("no of values in a list:",len(list_var))

print("----------------------------------------------------")

for i in range(0,len(list_var)):
    print(f"value at {i} position is {list_var[i]}")

print("------------- update value of list --------------")

list_var[4] = 111

for i in range(0,len(list_var)):
    print(f"value at {i} position is {list_var[i]}")

