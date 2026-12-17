# x mode => create a file

"""
fh = open('file.txt', 'xt')
fh.write('This file is created unsing \'x\' mode in python.\n')
fh.write('Next Line.')

fh.close()
"""

# w mode -> Open the file for writing. Overwrite the file
# Create a new file if file does not exist

'''
fh = open('file.txt', 'wt')
fh.write('This file is overwriting unsing \'w\' mode in python.\n')
fh.write('Have a nice day!.')
fh.close()

'''

# 'a' mode => Append mode
# if the file does not exist, 'a' mode creates the file.

'''

fh = open('file.txt', 'at')
fh.write('This content has been written unsing \'a\' mode\n')
fh.write('\'a\' mode used to add content at the end of the file.\n')
fh.write('Goodbye!\n')
fh.close()

'''


# with open('file.txt', 'rt') as fh:
#     content = fh.read()
# print(content)

# with open('file1.txt', 'xt') as fh:
#     fh.write('This file is created unsing \'x\' mode in python.\n')
#     fh.write('Bye.')


# os.path.exists()

# import os
#
"""
filename = 'file1.txt'
if os.path.exists(filename):
    print('File exists')
else:
    print('File does not exist')
"""

# pathlib.Path.exists()

from pathlib import Path

filename = Path('file2.txt')
if filename.exists():
    print('File exists')
else:
    print('File does not exist create it')
    fh=open(filename,'xt')
    fh.write('This file is created unsing \'x\' mode in python.\n')
    fh.close()
