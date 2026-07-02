#import random as rand_obj
from random import random , randint , randrange

### Generating floating point value using random
val = random()
print(val)
### Generating a whole number using random
product_id = round(random()*100000)
prod_id = str(product_id)
print(prod_id)

recharge_card = round(random() * 1000000000000000) + 1233123535255355
rech_card = str(recharge_card)
print(rech_card)

### RandInt to generate range a value without step
fn = randint(0,5)
sn = randint(0,5)
print(f'The sum of {fn} and {sn} is {fn+sn}')

#### RandRange generates an integer from a given arguments
val1 = randrange(11) #stop
print(val1)
val2 = randrange(1,11) ### start, stop
print(val2) 
val3 = randrange(1, 11, 2) ### start stop, step
print(val3)