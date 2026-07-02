
### Non Default Parameter

def sum_nums(fn : int , sn : int) -> int:
    '''This Function sum two integer nums and returns their sum
            fn ::: data type ::: Integer
            sn ::: date type ::: integer
    '''
    return fn + sn

res = sum_nums(2 , 5)
print(res)
res2 = sum_nums(45 , 78)
print(res2)

def get_full_names(first_name : str , second_name : str) -> str:
    '''This function print two strings and returns the full name
             first_name ::: data type ::: string
             second_name ::: data type ::: string'''
    return f'Full Name is :::: {first_name} {second_name}'

full_names = get_full_names('James', 'Bourn')
print(full_names)

full_names= get_full_names('Sarah', 'Wilcox')
print(full_names)