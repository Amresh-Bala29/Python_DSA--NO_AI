# File Handling
"""
#opening and reading handle.txt
with open("handle.txt", "r") as file:
    print(file.read())
"""

#readline
with open('handle.csv') as file:
    line1 = file.readline()
    print(line1)