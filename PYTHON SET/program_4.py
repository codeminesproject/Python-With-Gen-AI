
set_var = {12,45,65,89,23}
print("values of set:",set_var)
print("no of values in set:",len(set_var))
print("datatype of set:",type(set_var))

print("**** insert 101 in a set ******")

set_var.add(101)
print("values of set:",set_var)
print("no of values in set:",len(set_var))

print("**** insert 202,303,404 in a set ******")

set_var.update([202,303,404])
print("values of set:",set_var)
print("no of values in set:",len(set_var))