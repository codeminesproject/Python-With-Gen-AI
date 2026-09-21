
age = int(input("Please enter age: "))

if age>=60:
    print("You are Senior Citizen")
elif age>=18 and age<60:
    print("You are Adult")
elif age>=3 and age<18:
    print("You are Minor")
elif age>=0 and age<3:
    print("You are Infant")
else:
    print("Invalid Age")