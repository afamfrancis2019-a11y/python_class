try:

    dataPath = r"fileHandles\files\myData.bin"
    with open(dataPath, mode = 'rb') as fh:
      csv_data = fh.readlines()
    print(csv_data)
    if fh.closed:
     print('File closed successfully')
    else:
     print('File not closed')
except FileNotFoundError as fl:
  print('Check Your file')
finally:
  print('File closed successfully')