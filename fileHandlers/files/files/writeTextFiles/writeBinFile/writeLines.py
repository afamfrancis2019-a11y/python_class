datapath = r'fileHandlers\files\files\writeTextFiles\writeBinFile\myData.bin'
with open(datapath , mode = 'wb')  as fh:
    csv_data = fh.writelines(['ID\t\tNAME\t\tAGE\t\tGENDER\t\t\n','1 , Paul , 33 , Male , 12345.09\n'])
    print(csv_data)
if fh.closed:
    print('file closed sucesssfully')
else:
    print('file not closed')    