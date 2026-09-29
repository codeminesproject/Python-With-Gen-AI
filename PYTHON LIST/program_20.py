
list_var = [54,11,89,54,101,202,303,33,88,6,99,122]

print("min value from list:",min(list_var))

print("--------------------------------------------------")

min = list_var[0]

for i in range(1,len(list_var)):
    if min > list_var[i]:
        min = list_var[i]

print("min value:",min)

