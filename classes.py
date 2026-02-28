# A class is like a blueprint for creating objects. An object has properties and methods(functions) associated with it. Almost everything in Python is an object

#Create class
class User:
    #constructor
    def __init__(self, name, email, age):
        self.name = name
        self.email = email
        self.age = age

    def sayHello(self):
        return f'Hello {self.name} and I am {self.age}'
    
    def has_birthday(self):
        self.age += 1


#extend
class Customer(User):
     #constructor
    def __init__(self, name, email, age):
        self.name = name
        self.email = email
        self.age = age
        self.balance = 0

    def set_balance(self, balance):
        self.balance = balance

    def sayHello(self):
        return f'Hello {self.name} and I am {self.age} and balance is {self.balance}'

#obj
rp = User('Roopa', 'rp@gmail.com', 30)

print(type(rp))

print(rp.name, rp.age)

rp.has_birthday()

print(rp.sayHello())

print('------------------')

c = Customer('RP', 'r@gmail.com', 30)
c.set_balance(5000)
print(c.sayHello())
