# A Dictionary is a collection which is unordered, changeable and indexed. No duplicate members.
# Read more about dictionaries at https://docs.python.org/3/tutorial/datastructures.html#dictionaries


#create
person = {
    'first_name':'John',
    'last_name':'Doe',
    'age':30
}

print(person, type(person))

#create using constructor
person2 = dict(first_name='John', last_name='Doe')

print(person2, type(person2))


#Get value
print(person['first_name'])
print(person.get('first_name'))

#add key value
person['phone'] = '111111'
print(person)

# get all keys
print(person.keys())

#get items
print(person.items())

#copy
copy_person = person.copy()
copy_person['city'] = 'xyz'
print(copy_person)


#remove 
del(person['age'])
person.pop('phone')
print(person)

#length
print(len(person))

#clear
person.clear()
print(person)

#List of dictionaries
people = [
    {'name':'A', 'age':20},
    {'name':'B', 'age':30}
]

print(people)
print(people[1]['name'])
