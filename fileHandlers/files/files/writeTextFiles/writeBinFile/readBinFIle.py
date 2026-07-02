try:

    datapath = r'fileHandlers\files\writeTextFiles\writeBinFile\myData.bin'
    with open(datapath , mode = 'rb')  as fh:
    csv_data = fh.readlines()
    print(csv_data)
if fh.closed:
    print('file closed sucesssfully')
else:
    print('file not closed')    
except FileNotFoundError as fl:
print ('check Your File')
finally:    
   print('file closed sucesssfully')

