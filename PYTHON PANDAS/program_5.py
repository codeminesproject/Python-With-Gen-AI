
import pandas

# read excel file
location = "C:\\CodeMines\\CodeMines Excel\\PYTHON FILES\\student_marks.xlsx"
df=pandas.read_excel(location)
print(df)

# get only Student Name and Maths Marks

result_df = df[["Student Name","Maths"]]

print(result_df)


