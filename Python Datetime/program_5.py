
from datetime import datetime

# convert datetime into string format
# 2026-09-02 21:26:00.000000 -> 02-09-2026
# 2026-09-02 21:26:00.000000 -> 09-02-2026

current_date_time = datetime.now()
print("Current Date & Time:",current_date_time)
print("datatype:",type(current_date_time))


print("----------------------------------------------------------")

# str_date = current_date_time.strftime("%d-%m-%Y")
str_date = current_date_time.strftime("%m-%d-%Y")
print("Current Date in string format:",str_date)
print("datatype:",type(str_date))
