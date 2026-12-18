# Opening a file in python
# open(file_name, mode_to_open)
# Modes: r, x, w, a , t, b

file_handler = open('lence.txt', 'rt')

content = file_handler.read()

file_handler.close()
print(content)
