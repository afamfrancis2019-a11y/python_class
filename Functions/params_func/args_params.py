### Args Parameter

def sum_nums(*args :int) -> tuple:
    return sum(args)

res = sum_nums(12, 45,89,34,77,34 ,100 , 345)
print(res)

res = sum_nums(2, 78 , 9, 56,8)
print(res)

def get_full_names(*names : str ) -> tuple :
    return names

full_names = get_full_names('James', 'Bourn')
print(full_names[0])

full_names = get_full_names('Sarah', 'Wilcox')
print(full_names)

full_names = get_full_names()
print(full_names)