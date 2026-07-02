

dataPath = r"fileHandlers\files\mydata.csv"
with open(dataPath, mode= 'w') as fh:
    csv_data = fh.writelines(['ID\t\t NAME\t\t AGE\t\t GENDER\t\t\n','1,\t\t John\t\t23\t\tMale\t\t\'n' ,'2\t\tPeter\t\t23\t\t Male\t\t \n'])
    
if fh.closed:
    print('File closed successfully')
else:
    print('File not closed')