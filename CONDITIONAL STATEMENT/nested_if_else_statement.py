
"""
ATM Cash Withdrawal:

1. Please enter pin number
2. if pin correct then ask user to enter amount otherise display message wrong pin/ incorrect pin
3. if amount is multiplies of 100 then check for daily limit otherwise show message please enter amount multiple of 100
4. if amount is less than withdrawal limit then check balance otherise show you exhausted daily withdrawal limit
5. if amount is less or equal to balance then show amount withdrawal successfull otherise show insufficient balance 

"""

pin_number = 1234
withdrawal_limit = 20000
balance = 120000

user_pin = int(input("Please enter pin number: "))

if user_pin == pin_number:
    user_amount = int(input("Please enter amount: "))
    if user_amount%100 == 0:
        if user_amount <= withdrawal_limit:
            if user_amount <= balance:
                print("Success")
            else:
                print("Insufficient Balance")
        else:
            print("you exhausted daily withdrawal limit")
    else:
        print("Amount should be multiple of 100")
else:
    print("incorrect pin")
