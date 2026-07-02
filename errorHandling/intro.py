def mathApp():
    num = 30
    val = 0
    print(num/val)

try:
    mathApp()

except ZeroDivisionError as err:
    print(f'Error : {err}')

finally:
    print('Code Executed Sucessfully')