
student_dict = {"roll_no":1,
                "name":"Adarsh Mishra",
                "mobile":"1234567890",
                "address":"Mumbai",
                "percentage":67.87,
                "student_id":1
                }

print("values of dictionary:",student_dict)
print("no of key pair in dictionary:",len(student_dict))

print("**** remove key mobile from dictionary Method 1: del ****")

del student_dict["mobile"]

print("values of dictionary:",student_dict)
print("no of key pair in dictionary:",len(student_dict))

print("**** remove key percentage from dictionary Method 2: pop() ****")

student_dict.pop("percentage")

print("values of dictionary:",student_dict)
print("no of key pair in dictionary:",len(student_dict))

print("**** remove last key value pair from dictionary ****")

student_dict.popitem()

print("values of dictionary:",student_dict)
print("no of key pair in dictionary:",len(student_dict))


