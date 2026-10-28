
import pandas

# read csv file
location = "C:\\CodeMines\\CodeMines Excel\\PYTHON FILES\\student_data.csv"
df=pandas.read_csv(location)
print(df)

print("datatype of df:", type(df))