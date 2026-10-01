"""
Python Dictionary:

dict_var = {"key":"value","key":"value"}

in dictionary we can store any datatype value i.e. int, float, string, list,set ,tuple, dictionary

"""

# create dictionary for student

student_dict = {"roll_no":1,"name":"Adarsh Mishra","mobile":"1234567890","address":"Mumbai","percentage":67.87}

print("dictionary:",student_dict)
print("no of values in a dictionary:",len(student_dict))
print("datatype of dictionary:",type(student_dict))

# create dictionary with list value

dict_1 = {"id":1,"list":[67,54,9,11,23],"tuple":(11,22,33,44,55),"set":{34,45,56,67},"dictionary":{"roll_no":1,"name":"CodeMines"}}
print(dict_1)
print("length of dict_1:",len(dict_1))