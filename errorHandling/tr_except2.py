from io import UnsupportedOperation
try:
    fh = open('hello.txt' , 'w')
    if fh.writable():
        txt = fh.write('Hello World\n')
        print(txt)
    else:
        print('Check ur file')
except (FileNotFoundError , UnsupportedOperation ) as e:
    if isinstance(e, FileNotFoundError):
        print('File not found. Please check the file name and path.')
    elif isinstance(e, UnsupportedOperation):
        print('File not opened in read mode.')
    print('File not found . Please check the file name and path.')