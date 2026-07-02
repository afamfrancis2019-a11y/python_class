import io

try:
    fh = open('hell.txt', 'w')
    txt = fh.read()
    print(txt)

except FileNotFoundError as err:
    print(f'Error:{err}')

except io.UnsupportedOperation as orr:
    print(f'Error:{orr}')

finally:
    print('file is closed')