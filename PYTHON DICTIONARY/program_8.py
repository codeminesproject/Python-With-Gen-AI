
dict_1 = {"id":1,"name":"Adarsh Pandey"}
dict_2 = {"mobile":"1234567890","address":"mumbai"}

dict_1.update(dict_2)

print("value of dictionary 1:",dict_1)

print("---------------------------------------------------------")

# method 1: with copy property

dict_1= dict_2.copy()

print("value of dictionary 1 after copy:",dict_1)
print("value of dictionary 2 after copy:",dict_2)

print("------------------------------------------------------------")

# method 1: without copy property

dict_1 = {"id":1,"name":"Adarsh Pandey"}
dict_2 = {"mobile":"1234567890","address":"mumbai"}

dict_1= dict_2

print("value of dictionary 1 after copy:",dict_1)
print("value of dictionary 2 after copy:",dict_2)

print("---------------------------------------------------------")

dict_1.clear()

print("value of dictionary 1 after clear:",dict_1)

