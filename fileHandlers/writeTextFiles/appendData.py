


dataPath = r"fileHandlers\files\mydata.csv"
with open(dataPath, mode= 'a') as fh:
    csv_data = fh.writelines(['5\t\tAnn\t\t27\t\tFemale\t\t\n','3,\t\t Barth\t\t16\t\tMale\t\t\n','2\t\tPeter\t\t23\t\t Male\t\t\n'])
    
if fh.closed:
    print('File closed successfully')
else:
    print('File not closed')