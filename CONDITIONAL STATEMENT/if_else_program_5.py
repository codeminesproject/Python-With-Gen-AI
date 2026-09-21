
isIndianCitizen = "n"
age = 15

print("Condition 1: Is indian citizen?",(isIndianCitizen=="y"))
print("Condition 2: Is age equal or above 18?",(age>=18))

if (isIndianCitizen=="y") and (age>=18):
    print("Eligible to vote")
else:
    print("Not eligible to vote")