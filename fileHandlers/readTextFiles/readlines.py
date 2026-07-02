
dataPath = r"fileHandlers\files\apps.csv"
with open(dataPath) as fh:
    csv_data = fh.readlines()
    print(csv_data [1])
if fh.closed:
    print('File closed successfully')
else:
    print('File not closed')