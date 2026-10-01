
student_dict = {"roll_no":1,
                "name":"Adarsh Mishra",
                "mobile":"1234567890",
                "address":"Mumbai",
                "percentage":67.87,
                "student_id":1
                }

print("get value of roll no:",student_dict["roll_no"])
print("get value of name:",student_dict["name"])
print("get value of mobile:",student_dict["mobile"])
print("get value of address:",student_dict["address"])
print("get value of percentage:",student_dict["percentage"])
print("get value of student_id:",student_dict["student_id"])

print("***** get only keys from dictionary ******")

print(student_dict.keys())

for key in student_dict.keys():
    print(key)

print("***** get only values from dictionary ******")

print(student_dict.values())

for val in student_dict.values():
    print(val)

print("******* access values of dictionary from keys using for loop ******")

for key in student_dict.keys():
    print(f"get value of {key}: {student_dict[key]}")

print("******* access key and value pair from dictionary *******")

for item in student_dict.items():
    print(item)

