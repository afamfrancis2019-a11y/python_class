
dataPath = r"fileHandlers\files\data.csv"
with open(dataPath, mode= 'w') as fh:
    csv_data = fh.write('1,Paul ,33, Male, 12345.09\n')
    print(csv_data)
if fh.closed:
    print('File closed successfully')
else:
    print('File not closed')