
from datetime import date

birth_date = date(2004,12,22)

print("birth date:",birth_date)

age = date.today().year - birth_date.year

print("Age:",age)

difference_in_days = date.today() - birth_date

print("difference in days:",difference_in_days)