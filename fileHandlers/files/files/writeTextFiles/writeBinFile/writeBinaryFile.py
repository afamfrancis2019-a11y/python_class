
path = r'fileHandlers\files\files\writeTextFiles\writeBinFile\myCv.pdf'
with open(path ,  mode= 'wb')as fh:
    fh.write(b'I love python , it beautiful!!!')