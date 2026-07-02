path = "C:\\Users\\HP\\Desktop\\PythonClass\\fileHandlers\\filesAndPath\\path.txt"
fh = open(path)
str_data = fh.read()
print(str_data)
fh.close()
if fh.closed:
    print('File closed successfully')
else:
    print('File not closed')