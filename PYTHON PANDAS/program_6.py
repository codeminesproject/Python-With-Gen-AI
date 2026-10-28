
import pandas

# read excel file
location = "C:\\CodeMines\\CodeMines Excel\\PYTHON FILES\\student_marks.xlsx"
df=pandas.read_excel(location)
print(df)

df["Total Marks"]=df["Maths"]+df["Science"]+df["English"]

df["Percentage"] = (df["Total Marks"]/300)*100

print(df)

# generate excel file

df.to_excel("C:\\CodeMines\\CodeMines Excel\\PYTHON FILES\\student_marks_with_total.xlsx",index=False,sheet_name="Student Data")

print("file generated")