
# try with multiple except

try:
    num_1 = int(input("Please enter first number: "))
    num_2 = int(input("Please enter second number: "))

    div = num_1/num_2

    print("division:",div)

    list_var = [34,67,div]

    print("value at 5th position: ",list_var[5])
except ZeroDivisionError as z:
    print(f"value of num_2 should not be 0")
except IndexError as i:
    print(f"invalid index")
except Exception as e:
    print("Error:",e)
    print("Type of error:",type(e))


