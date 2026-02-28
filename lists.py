# A List is a collection which is ordered and changeable. Allows duplicate members.

#create a list
number = [1, 2, 3, 4, 5]

#using constructor
number2 = list((1, 2, 3, 4, 5))

print(number, number2)

fruits = ['apple', 'orange', 'banana', 'kiwi']


#get using index
print(fruits[1])

#length
print(len(fruits))

#append
fruits.append('mango')
print(fruits)

#remove
fruits.remove('kiwi')
print(fruits)

#insert
fruits.insert(1,'blueberry')
print(fruits)

#remove
fruits.pop(2)
print(fruits)

#update value
fruits[2] = 'papaya'

#reverse
fruits.reverse()
print(fruits)


#sort-alphabetically
fruits.sort()
print(fruits)

#reverse sort
fruits.sort(reverse=True)
print(fruits)