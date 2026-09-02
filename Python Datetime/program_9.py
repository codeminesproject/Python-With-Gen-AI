
from datetime import datetime,timedelta

current_date_time = datetime.now()

print("current date & time:",current_date_time)

print("----- date after 20 days -----------")

date_after_20_days = current_date_time + timedelta(days=20)
print(date_after_20_days)

print("----- create custom date 1 -----------")

custom_date_1 = current_date_time + timedelta(days=20,hours=26,weeks=5)
print(custom_date_1)

print("----- Method 1: date before 180 days -----------")

custom_date_2 = current_date_time + timedelta(days=-180)
print(custom_date_2)

print("----- Method 2: date before 180 days -----------")

custom_date_3 = current_date_time - timedelta(days=180)
print(custom_date_3)

print("----- create custom date 1 -----------")

custom_date_1 = current_date_time + timedelta(days=20,hours=26,weeks=5)
print(custom_date_1)



