
from datetime import datetime

# convert 02 September 2026 -> 2026-09-02 00:00:00.000

str_date = "02 September 2026"

print("Current Date in string:",str_date)
print("datatype:",type(str_date))

print("---------------------------------------------------------")

dt_date = datetime.strptime(str_date,"%d %B %Y")

print("Current Date in datetime:",dt_date)
print("datatype:",type(dt_date))

