#### Default Parameter
def sum_nums(fn : int = 0, sn : int =0) -> int:
    return fn + sn

res = sum_nums()
print(res)

res = sum_nums(2,8)
print(res)

def get_full_names(first_name : str = 'Kola' , second_name : str = 'Ola') -> str:
    return f'First Name ::: {first_name} , Second Name :::: {second_name}'

full_names = get_full_names()
print(full_names)

full_names = get_full_names('Sarah' , 'Wilcox')
print(full_names)

full_names = get_full_names()
print(full_names)