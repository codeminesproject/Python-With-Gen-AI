# manage exception using raise

try:
    num_1 = int(input("Please enter num_1: "))
    num_2 = int(input("Please enter num_2: "))

    if num_1<=0:
        raise ValueError("num_1 should not be zero or less than zero")
    if num_2<=0:
        raise ValueError("num_2 should not be zero or less than zero")

    div = num_1 / num_2


except Exception as e:
    print("Error Type:",type(e))
    print("Error Message:",e)
    print("line no:",e.__traceback__.tb_lineno)
    print("Something went wrong")

