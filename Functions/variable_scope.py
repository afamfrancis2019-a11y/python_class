name = 'John'   ### Global Variable
def get_name():
    name = 'Kola'
    age = 34 ### Local Variable
    return name , age

def set_name(user_name ) :  ### user_name is a local variable
    name = user_name

set_name('Kola')
print(get_name())