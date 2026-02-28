# A Tuple is a collection which is ordered and unchangeable. Allows duplicate members.
 
#Create tuple
t = ('a', 'b', 'c', 'd', 'e')

#constructor
t1 = tuple(('a', 'b', 'c', 'd', 'e'))

print(t, t1)

#If only one item, It treats as string
single = ('a')
print(type(single))

#If only one item but followed by a comma, It treats as tuple
continuous = ('a',)
print(type(continuous))

#Get by index
print(t[2])


#tuple is unchangeable
#t[2] = 'x' #doesn't work

#delete tuple
del t1
#print(t1) # this will throw an error

#length
print(len(t))


# A Set is a collection which is unordered and unindexed. No duplicate members.

my_set = {'a', 'b', 'c', 'd', 'e'}


#check item in set
print('a' in my_set)


#add
my_set.add('f')
print(my_set)  #{'e', 'f', 'a', 'c', 'd', 'b'} unordered.

#add duplicate
my_set.add('f')
print(my_set)  #{'e', 'f', 'a', 'c', 'd', 'b'} unordered.

#remove item
my_set.remove('e')
print(my_set)


#clear set
my_set.clear()
print(my_set) #output - set()

del my_set
#print(my_set) #output - Error