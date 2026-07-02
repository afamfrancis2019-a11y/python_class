import random 

uppercase = 'sefgtgbhhjuikn'
lowercase = 'GYHNNHUNNGGB'
numbers = '11323456777655' 
characters = ',../////'
all = uppercase + lowercase + numbers + characters 

length = 16
password = "".join(random.sample(all, length))
print(password) 
