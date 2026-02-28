# A function is a block of code which only runs when it is called. In Python, we do not use parentheses and curly brackets, we use indentation with tabs or spaces

def sayHello(name):
    print(f'hello {name}')

sayHello('Roopa')

#default params
def sayHello(name='A'):
    print(f'hello {name}')

sayHello()

#return values
def getValue(n1, n2):
    total =  n1 + n2
    return total

total = getValue(10,10)
print(total)

# A lambda function is a small anonymous function.
# A lambda function can take any number of arguments, but can only have one expression. Very similar to JS arrow functions

getSum = lambda n1, n2 : n1 + n2
print(getSum(10,10))
  