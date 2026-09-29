
list_var = [54,11,89,54,101,202,303,33,88,99,122]

print("value of list:",list_var)
print("no of values in a list:",len(list_var))

print("--- fetch first value from list ----")

print(list_var[0])

print("--- fetch last value from list ----")

print(list_var[-1])
print(list_var[len(list_var)-1])

print("--- fetch first five values from list ----")

print(list_var[0:5])
print(list_var[:5])

print("--- fetch value from position 2 to 6 from list ----")

print(list_var[2:7])

print("--- fetch value from 5th position to end from list ----")

print(list_var[5:len(list_var)])
print(list_var[5:])

print("--- fetch last 5 values from list ----")

print(list_var[-5:])