


dataPath = r"fileHandlers\files\mydata.bin"
with open(dataPath, mode= 'wb') as fh:
    csv_data = fh.writelines([b'ID\t\tNAME\t\tAGE\t\tGENDER\t\t\n',b'1,\t\t John\t\t23\t\tMale\t\t\n' ,b'2\t\tPeter\t\t23\t\t Male\t\t \n'])
    
if fh.closed:
    print('File closed successfully')
else:
    print('File not closed')