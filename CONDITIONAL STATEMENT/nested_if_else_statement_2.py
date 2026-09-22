
"""
1. check wheather first number is less than second number or greater than or equal to

"""

num_1 = -800
num_2 = -200

if num_1>0 and num_2>0:
    if num_1<=num_2:
        if num_1 < num_2:
            print("num 1 is less than num 2")
        else:
            print("num 1 is equal to num 2")
    else:
        print("num 1 is greater than num 2")
else:
    if num_1 <= 0:
        print("num 1 is invalid")
    else:
        print("num 1 is valid")

    if num_2 <= 0:
        print("num 2 is invalid")