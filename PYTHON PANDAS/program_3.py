
import pandas

# read excel file
location = "C:\\CodeMines\\CodeMines Excel\\PYTHON FILES\\student.xlsx"

# readt sheet student data

student_df = pandas.read_excel(location,sheet_name='Student Data')
print(student_df)

course_df = pandas.read_excel(location,sheet_name='Course Data')
print(course_df)

