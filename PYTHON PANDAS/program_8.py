import pandas

emp_df = pandas.read_excel("C:\\CodeMines\\CodeMines Excel\\PYTHON FILES\\employee_data.xlsx")

print("Total salary:",emp_df["Salary"].sum())
print("Min salary:",emp_df["Salary"].min())
print("Max salary:",emp_df["Salary"].max())

print("******** city wise total salary ********")

city_df = emp_df.groupby(["City"])["Salary"].sum()

print(city_df)

print("******** state wise city wise department wise total salary ********")

city_df = emp_df.groupby(["State","City","Department"])["Salary"].sum()

print(city_df)