# A module is basically a file containing a set of functions to include in your application. There are core python modules, modules you can install using the pip package manager (including Django) as well as custom modules
import datetime

from datetime import date

import time

#custom import
import validator 

from validator import validate_email
#type1
today = datetime.date.today()

print(today)

#type2
today1 = date.today()
print(today1)


timestamp = time.time()

print(f'timestamp :{timestamp}')

print('-------------')
email = 'test.com'
if validate_email(email):
    print('Valid email')
else:
    print('Bad email')