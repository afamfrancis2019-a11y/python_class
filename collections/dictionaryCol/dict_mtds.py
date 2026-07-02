### Creating Dictionary using curley braces
fav_fruits = {'one' : 'Mango' , 'two' : 'Apple' , 'three' : 'Guava' , 'four' : 'Grape'}

dict_items = fav_fruits.items()
print(dict_items.mapping)

get_item = fav_fruits.get('two', None)
print(get_item)
print(fav_fruits)

pop_item = fav_fruits.pop('two')
print(pop_item)
print(fav_fruits)

pop_item_it = fav_fruits.popitem()
print(pop_item_it)
#print(fav_fruits)