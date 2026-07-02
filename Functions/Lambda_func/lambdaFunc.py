# Lambda function is a small anonymous function
# A lambda function can take any number of
# arguments, but can only have one expression.

user_names = lambda fname , sname : print(fname , sname)
user_names('Peter', 'Paul')

sum_num = lambda sn , fn : int(sn) + int(fn)
res = sum_num(34,67)
print(res)


name_format = lambda name : name.title()
name_title = name_format('john')
print(name_title)

sum_nums = lambda nums : sum(nums)
print(sum_nums([12,34,21,56,89]))
print(sum_nums((23,98,45,97,80,12)))


#### Write a lambda function to sum all the values
data = {
    'one' : 12,
    'tow' : 34,
    'three': 56,
    'four': 45
}

val_sum = lambda val : sum(val.values())
print(val_sum(data))

keys = data.keys()
set_keys = set(keys)
for key in set_keys:
    print(key.upper())


