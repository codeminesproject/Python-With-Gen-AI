
marksheet = "y"

aadhar_card = "n"
ration_card = "n"


result=(marksheet=="y") and (aadhar_card=="y" or ration_card=="y")

print("having all documets?",result)