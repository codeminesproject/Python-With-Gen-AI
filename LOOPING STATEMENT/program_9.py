"""
continue: continue is keyword used to skip executing logic when specific condition met
"""


for i in range(1,11):
    result = i + 5
    if result==12:
        continue
    print(i)

print("Program Completed")
