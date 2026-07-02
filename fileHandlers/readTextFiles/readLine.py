
dataPath = r"fileHandlers\filesAndPath\apps.csv"
with open(dataPath) as fh:
    csv_data = fh.readline()
    print(csv_data)
if fh.closed:
    print('File closed successfully')
else:
    print('File not closed')