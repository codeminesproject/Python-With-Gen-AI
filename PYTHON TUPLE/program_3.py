
tuple_var = (45,32,66,99,20)

print("values of tuple:",tuple_var)
print("no of values in tuple:",len(tuple_var))
print("datatype of tuple:",type(tuple_var))

"""

add 101 in tuple and remove 66 from tuple

"""

print("***** Step 1: convert tuple into list ******")

# list class is used to convert any datatype into list

list_var = list(tuple_var)

print("values of list:",list_var)
print("no of values in list:",len(list_var))
print("datatype of list:",type(list_var))

print("**** Step 2: Perform Modifications ****")

# add 101 in tuple
list_var.append(101)

# remove 66
list_var.remove(66)

print("values of list:",list_var)

print("***** Step 3: convert list into tuple ******")

# tuple class is used to convert any datatype value into tuple

tuple_var = tuple(list_var)

print("values of tuple:",tuple_var)
print("no of values in tuple:",len(tuple_var))
print("datatype of tuple:",type(tuple_var))

