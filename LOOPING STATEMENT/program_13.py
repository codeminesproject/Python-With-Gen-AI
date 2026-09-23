

isContinue = "y"

while(isContinue=="y"):
    num = int(input("Please enter number: "))
    if num%2==0:
        print(f"{num} is even")
    else:
        print(f"{num} is odd")

    isContinue = input("Do you want to continue? ")