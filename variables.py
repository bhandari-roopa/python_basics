# A variable is a container for a value, which can be of various types

"""
VARIABLE RULES:
  - Variable names are case sensitive (name and NAME are different variables)
  - Must start with a letter or an underscore
  - Can have numbers but can not start with one
"""
x = 10

y = 12.5

z = 'Hello World'

is_good = True

#print values
print(x)

print(y)

print(z)

print(is_good)

#print type of variables.
print(type(x))

print(type(y))

print(type(z))

print(type(is_good))


#Type casting
a = int(y)
b = float(a)

print(a)
print(b)


#Basic math
w = x + y
print(w)