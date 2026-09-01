
description = "hello welcome to codemines computer"

print("first five characters of description:",description[0:5])
print("first ten characters of description:",description[0:10])
print("first ten characters of description:",description[:10])

print("----------------------------------------------------------------")

print("get codemines from description:",description[17:26])

print("----------------------------------------------------------------")

search_word = "codemines"

start_index = description.find(search_word)
total_characters = len(search_word)
end_index = start_index + total_characters

print("start index of codemines:",start_index)
print("no of characters in codemines:",total_characters)

print("get codemines from description:",description[start_index:end_index])

print("----------------------------------------------------------------")

print("get last character from description:",description[-1])
print("get second last character from description:",description[-2])
print("get third last character from description:",description[-3])

print("----------------------------------------------------------------")

print("get last eight characters from description:",description[-8:])

print("----------------------------------------------------------------")

name = "CodeMines"

print("reverse:",name[::-1])
print("reverse:",name[::-2])
print("reverse:",name[::-3])





