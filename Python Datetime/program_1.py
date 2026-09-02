
import datetime

"""
datetime.datetime.now()
first datatime is a module
second datetime is a class inside module
now() is a function inside class datetime

"""

current_datetime = datetime.datetime.now()

print("Current Date & Time:",current_datetime)
print("datatype:",type(current_datetime))

print("-------------------------------------------")

current_date = datetime.date.today()
print("Current Date:",current_date)
print("datatype:",type(current_date))