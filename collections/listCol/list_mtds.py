names : list = [ 'John' , 'Paul', 'Peter' ,'Matt', 'Annah']
names.append('Dan')
names.insert(3, 'Mark')


pop_item4 = names.pop(3)
print(pop_item4)
num_count = names.count('Annah')
print(num_count)

names.extend(['Bola' , 'Tola' , 'Funmi'])
print(names)

item_index = names.index('Matt')
print(item_index)

item_index = names.index('Matt' , 3)
print(item_index)

item_index = names.index('Matt' , 5 , 8)
print(item_index)

##names.remove('Matt')
##print(names)
names.reverse()
print(names)
names.sort( reverse = True)
print(names)

new_list = names.copy()
print(new_list)

names.clear()
del names
print(names)