
tuple_var = (45,32,66,99,20)

print("values of tuple:",tuple_var)
print("no of values in tuple:",len(tuple_var))
print("datatype of tuple:",type(tuple_var))

print("value at 0 position:",tuple_var[0])

print("** access value of tuple using for loop ***")

for i in range(0,len(tuple_var)):
    print(f"value at {i} position is {tuple_var[i]}")

print("** access value of tuple using for each loop ***")

for val in tuple_var:
    print(val)