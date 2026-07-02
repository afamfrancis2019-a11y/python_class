### UIsing add method
lap_brand = set()
lap_brand.add('Dell')
lap_brand.add('Hp')
lap_brand.add('Lenovo')
lap_brand.add('Macbook')
lap_brand.add('Acer')

piop_item = lap_brand.pop()
print(piop_item.upper()[0])

lap_brand.remove('Acer')
lap_brand.discard('Acergddgtr')
new_set = lap_brand.copy()
lap_brand.update(['Biro' , 'Pin'])
print(new_set)
lap_brand.clear()
print(lap_brand)