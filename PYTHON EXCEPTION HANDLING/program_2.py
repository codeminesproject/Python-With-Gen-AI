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
except Exception as e:
    print("Error Type:",type(e))
    print("Error Message:",e)
    print("line no:",e.__traceback__.tb_lineno)
    print("Something went wrong")

