datapath = r"fileHandlers\files\apps.csv"
with open(datapath)  as fh:
    csv_data = fh.readlines()
    print(csv_data)
if fh.closed:
    print('file closed sucesssfully')
else:
    print('file not closed')    