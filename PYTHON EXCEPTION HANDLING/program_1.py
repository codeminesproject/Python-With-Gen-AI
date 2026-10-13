"""
Error: 
Type of Error:
1. Compile Time Error
2. Run Time Error

"""

try:

    num_1 = int(input("Please enter first number: "))
    num_2 = int(input("Please enter second number: "))

    add = num_1 + num_2
    print("addition:",add)

    div = num_1 / num_2
    print("Division:",div)

    mul = num_1 * num_2
    print("multiplication:",mul)
except:
    print("Something went wrong")

