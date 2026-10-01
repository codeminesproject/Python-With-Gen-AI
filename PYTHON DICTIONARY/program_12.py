
student_dict = {}

while True:

    key = input("Please enter key: ")

    if key not in student_dict.keys():

        value_type = int(input("1 -> int, 2 -> float anything for string: "))

        if value_type==1:
            student_dict[key] = int(input(f"Please enter value for {key}: "))
        elif value_type==2:
            student_dict[key] = float(input(f"Please enter value for {key}: "))
        else:
            student_dict[key] = input(f"Please enter value for {key}: ")

    else:
        print(f"{key} already exist")

    isContinue = input("Press y to continue else press anything: ")
    if isContinue!="y":
        break

print(student_dict)


