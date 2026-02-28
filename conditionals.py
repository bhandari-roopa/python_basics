# If/ Else conditions are used to decide to do something based on something being true or false
x = 10
y = 5


# Comparison Operators (==, !=, >, <, >=, <=) - Used to compare values
#else if
if x > y :
    print(f'{x} is grater than {y}')
else:
    print(f'{y} is greater than {x}')

#elif
if x > y :
    print(f'{x} is grater than {y}')
elif x == y:
    print(f'same')
else:
    print(f'{y} is greater than {x}')


#Nested if's
if x > 2:
    if x <= 20:
        print ('In btw 3 and 20')

# Logical operators (and, or, not) - Used to combine conditional statements
if x >= 10 and x <= 20:
    print('brtw 10 and 20')

if x >= 40 or x <= 20:
    print('brtw 10 and 20')

if not(x == y):
    print('x and y are not same')

# Membership Operators (in, not in) - Membership operators are used to test if a sequence is presented in an object
nums = [1,2,3,4,5]

if x in nums:
    print(f'{x} is in nums')

if y not in nums:
    print(f'{y} not in nums')


# Identity Operators (is, is not) - Compare the objects, not if they are equal, but if they are actually the same object, with the same memory location:
if x is y:
    print(x is y)

if x is not y:
    print(x is not y)