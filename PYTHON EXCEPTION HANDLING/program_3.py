
num_1 = int(input("Please enter first number: "))
num_2 = int(input("Please enter second number: "))

try:
    add = num_1 + num_2
    print("addition:",add)
except Exception as e:
    print("Error Type:",type(e))
    print("Error Message:",e)
    print("line no:",e.__traceback__.tb_lineno)
    print("Something went wrong")


try:
    div = num_1 / num_2
    print("Division:",div)
except Exception as e:
    print("Error Type:",type(e))
    print("Error Message:",e)
    print("line no:",e.__traceback__.tb_lineno)
    print("Something went wrong")

try:
    mul = num_1 * num_2
    print("multiplication:",mul)
except Exception as e:
    print("Error Type:",type(e))
    print("Error Message:",e)
    print("line no:",e.__traceback__.tb_lineno)
    print("Something went wrong")