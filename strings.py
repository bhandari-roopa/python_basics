# Strings in python are surrounded by either single or double quotation marks. Let's look at string formatting and some string methods

name = 'Roopa'

age = 30

#simple print msg
print('My name is ' + name + ' and I am ' + str(age))

#format
print('My name is  {name} and I am {age}'.format(name = name, age = age))


#fstrings
print(f'My name is {name} and I am {age}')


#methods
string = 'hello world'

# First letter uppercase
print(string.capitalize())


#all letters to uppercase
print(string.upper())

#all letters to lowercase
print(string.capitalize().lower())

#swap
print(string.swapcase())

#get length
print(len(string))


#replace
print(string.replace('world', 'India'))


#count occurrences
o = 'h'
print(string.count(o))

#startswith
print(string.startswith('hello'))

#endsWith
print(string.endswith('world'))

#split into a list
print(string.split())

#find position
print(string.find('w'))

#check alphanumeric
print(string.isalnum())

#check alphabetic
print(string.isalpha())

#check numeric
print(string.isnumeric())