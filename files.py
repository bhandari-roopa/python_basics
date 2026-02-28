# Python has functions for creating, reading, updating, and deleting files.

#open a file
myFile = open('dumb.txt', 'w')

#props
print(f'name { myFile.name}')
print(f'is closed { myFile.closed}')
print(f'Mode { myFile.mode}')

#write
myFile.write('I am learning python')
myFile.write('But I love Javascript')
myFile.close()

#Append
myFile = open('dumb.txt', 'a')
myFile.write(' too')
myFile.close()

#read
myFile = open('dumb.txt')
text = myFile.read(20)
print(text)