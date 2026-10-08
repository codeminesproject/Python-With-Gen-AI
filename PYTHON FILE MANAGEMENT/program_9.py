
import shutil

# copy file from source location to destination location

source = "C:\\CodeMines\\CodeMines Files\\sample.txt"
destination = "C:\\CodeMines\\Destination\\new_file.txt"

shutil.copy(source,destination)

print("file copied")