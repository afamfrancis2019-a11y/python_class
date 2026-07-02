"""
Non-void function : this is function that
returns data\ to the caller, it can return any data type
Syntax::
def <function name> (<parametre>):
    return <date>
    """

def withdraw()-> float :
    '''This function returns amount of money in float'''
    amount : float = 4500.0
    return amount

balance = withdraw()
print((balance -500 -100 - 500 -200) + 500000000)

def get_name() -> str:
    '''This function returns name as string'''
    name : str = 'John Doe'
    return name

user_name = get_name()
print(user_name[:4].upper())