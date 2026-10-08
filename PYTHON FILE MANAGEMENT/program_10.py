
import shutil

# move file from source location to destination location

source = "C:\\CodeMines\\CodeMines Files\\sample.txt"
destination = "C:\\CodeMines\\Destination\\new_file.txt"

shutil.move(source,destination)

print("file moved")