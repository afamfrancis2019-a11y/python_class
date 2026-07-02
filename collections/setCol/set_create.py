### Creating set collection using {}
fruits : set = {'Mango' , 'Apple' , 'Grape' , 'Guava' , 'Orange', 'Apple', 'Grape'}
### Checking Data type
print(type(fruits))
print(fruits)

#Creating set collection using set constructor
items = ('Pencil' , 'Pen' , 'Eraser' , 'Sharpner', 'Protractor' , 'Ruler' , 'Divider')
set_items = set(items)
print(set_items)


###Using set method
lap_brand = set()
lap_brand.add('Dell')
lap_brand.add('Hp')
lap_brand.add('Lenovo')
lap_brand.add('Macbook')
lap_brand.add('Acer')
lap_brand.add('Lenovo')
lap_brand.add('MacBook')
lap_brand.add('Acer')
print(lap_brand)