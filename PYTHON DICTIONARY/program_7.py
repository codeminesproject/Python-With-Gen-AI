
student_dict = {"roll_no":1,
                "name":"Adarsh Mishra",
                "mobile":"1234567890",
                "address":"Mumbai",
                "percentage":67.87,
                "student_id":1
                }

print("****** Method 1: access value using key ******")

print("get value of roll no:",student_dict["roll_no"])
print("get value of name:",student_dict["name"])
print("get value of mobile:",student_dict["mobile"])
print("get value of address:",student_dict["address"])
print("get value of percentage:",student_dict["percentage"])
print("get value of student_id:",student_dict["student_id"])



print("****** Method 2: access value using key ******")

print("get value of roll no:",student_dict.get("roll_no"))
print("get value of name:",student_dict.get("name"))
print("get value of mobile:",student_dict.get("mobile"))
print("get value of address:",student_dict.get("address"))
print("get value of percentage:",student_dict.get("percentage"))
print("get value of student_id:",student_dict.get("student_id"))

print("get value of email:",student_dict.get("email"))
print("get value of email:",student_dict.get("email","Key not found"))

