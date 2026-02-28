# A for loop is used for iterating over a sequence (that is either a list, a tuple, a dictionary, a set, or a string).
nums = [1,2,3,4,5,6]


#for
for num in nums:
    print(f'{num}')

print('-------------------')
#break
for num in nums:
    if num == 4:
        break
    print(f'{num}')

print('-------------------')
#continue
for num in nums:
    if num == 4:
        continue
    print(f'{num}')

print('-------------------')
#range
for i in range(len(nums)):
    print(nums[i])

print('-------------------')


#custom range
for i in range(0,10):
    print(f'num: {i}')

# While loops execute a set of statements as long as a condition is true.

print('-------------------')

count = 0
while count <= 10:
    print(f'count: {count}')
    count += 1