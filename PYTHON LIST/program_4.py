
list_var = [23,98.78,True,"CodeMines","1234567890"]

print(list_var)
print("no of values in a list:",len(list_var))

print("value at 0 position:",list_var[0])
print("value at 1 position:",list_var[1])
print("value at 2 position:",list_var[2])
print("value at 3 position:",list_var[3])
print("value at 4 position:",list_var[4])

print("----- display values of list using for loop --------")

for i in range(0,len(list_var)):
    print(f"value at {i} position {list_var[i]}")

print("--------- display value of list using for each loop ------------")

for value in list_var:
    print(value)