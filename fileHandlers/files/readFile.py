path ="fileHandlers?\\files\\apps.csv"
fh = open(path )
str_data = fh.read()
print(str_data)
fh.close()
if fh.closed:
    print('file closed sucesssfully')
else:
    print('file not closed')    