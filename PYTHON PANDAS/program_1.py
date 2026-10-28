
import pandas

# read excel file
location = "C:\\CodeMines\\CodeMines Excel\\PYTHON FILES\\student_marks.xlsx"
df=pandas.read_excel(location)
print(df)

print("datatype of df:", type(df))