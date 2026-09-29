
list_var = [54,11,89,54,101,202,303,33,88,6,99,122]

print("max value from list:",max(list_var))

print("--------------------------------------------------")

max = list_var[0]

for i in range(1,len(list_var)):
    if max < list_var[i]:
        max = list_var[i]

print("max value:",max)

