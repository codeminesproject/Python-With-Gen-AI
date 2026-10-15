
# try except with finally

try:
    num_1 = int(input("Please enter num 1: "))
    num_2 = int(input("Please enter num 2: "))

    div = num_1/num_2

    print("division:",div)

    
except Exception as e:
    print("Error Type:",type(e))
    print("Error Message:",e)
    print("line no:",e.__traceback__.tb_lineno)
    print("Something went wrong")
finally:
    print("Welcome to CodeMines Computer")