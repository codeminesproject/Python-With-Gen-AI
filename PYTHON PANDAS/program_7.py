
import pandas

student_dict = [
    {"id": 1, "name": "John", "age": 20},
    {"id": 2, "name": "Alice", "age": 22},
    {"id": 3, "name": "Bob", "age": 21},
    {"id": 4, "name": "Eve", "age": 23},
    {"id": 5, "name": "Charlie", "age": 20}
]

# convert dictionary data into dataframe
df = pandas.DataFrame(student_dict)
print(df)

# generate excel file   
df.to_excel("C:\\CodeMines\\CodeMines Excel\\PYTHON FILES\\student_data_1.xlsx", sheet_name="Student Data")