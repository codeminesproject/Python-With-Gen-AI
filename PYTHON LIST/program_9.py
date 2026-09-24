
list_var = [54,11,89,54,101,202,303,33]

print("value of list:",list_var)
print("no of values in a list:",len(list_var))

print("--- check 54 in a list ---")

result = 54 in list_var
print("Is 54 in a list?",result)

print("--- check 111 in a list ---")

result = 111 in list_var
print("Is 101 in a list?",result)

print("--- check 54 not in a list ---")

result = 54 not in list_var
print("Is 54 not in a list?",result)

print("--- check 111 in a list ---")

result = 111 not in list_var
print("Is 111 in a list?",result)