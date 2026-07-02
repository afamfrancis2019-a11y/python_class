emp_salary : list = [125.34, 856.34 , 234.65, 563.98 , 387.65, 865.34, 4678.98]

filter_obj = filter(lambda sal : sal < 500 , emp_salary)
new_data = list(filter_obj)
print(new_data)

### Class Work ###
users = ('Peter', 'James','bill','John','Paul','Matt', 'Sarah')
map_obj = map(lambda user : user.title(), users)
user_title = tuple(map_obj)
print(user_title)
filter_obj = filter(lambda user : 'a', user_title)
new_names = list(filter_obj)
print(new_names)

filter_obj2 = filter(lambda user : 'a' in user, user_title)
new_names2 = list(filter_obj2)
print(new_names2)

# ### Items that contains letter 'r'

objects =['book' , 'pen', 'biro', 'eraser', 'ruler', 'sharpner']

filter_obj3 = filter(lambda objects : 'r' in objects, )
new_objects = list(filter_obj3)
print(new_objects)
