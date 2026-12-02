
import pandas

# read excel file
location = "C:\\CodeMines\\CodeMines Excel\\PYTHON FILES\\student.xlsx"

# readt sheet student data

student_df = pandas.read_excel(location,sheet_name='Student Data')
print(student_df)

course_df = pandas.read_excel(location,sheet_name='Course Data')
print(course_df)

merge_df = pandas.merge(left=student_df,right=course_df,how='right',left_on="Name",right_on="Student Name")

print(merge_df)

# rename column

merge_df = merge_df.rename(columns={"Id_x":"Student Id","Id_y":"Course Id"}) 

print(merge_df)

final_df = merge_df[["Student Id","Student Name","Mobile","Email","Course Name"]]

print(final_df)