from datetime import datetime

current_date_time = datetime.now()
print("Current Date & Time:",current_date_time)
print("datatype:",type(current_date_time))


print("----------------------------------------------------------")

print("current year:",current_date_time.strftime("%Y"))
print("current short year:",current_date_time.strftime("%y"))

print("current month:",current_date_time.strftime("%m"))
print("current month in words:",current_date_time.strftime("%B"))
print("current month in words:",current_date_time.strftime("%b"))

print("current day:",current_date_time.strftime("%d"))
print("current day in words:",current_date_time.strftime("%A"))
print("current day in words:",current_date_time.strftime("%a"))

print("current hours:",current_date_time.strftime("%H"))
print("current minutes:",current_date_time.strftime("%M"))
print("current seconds:",current_date_time.strftime("%S"))

