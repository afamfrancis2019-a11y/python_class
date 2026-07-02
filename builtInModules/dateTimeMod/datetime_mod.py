from datetime import datetime

#Creating datetime object
dt_obj = datetime(2020, 3, 19, 12, 45,30,1000)
print(dt_obj) # 2020-03-19 12:45:30.001000

datetime_obj = datetime(year=2020, month=3, day= 19, hour=12, minute=45, second=30, microsecond=1000)
print(datetime_obj) # 2020-03-19 12:45:30.001000

#Creating current datetime object from datetime using now() method
dt_now = datetime.now()
print(dt_now)

#Creating datetime object from timestamp
dt_time_stamp = datetime.fromtimestamp(13245675445)
print(dt_time_stamp) # 2390-06-06 09 09:17:25

### Access datetime object
dt_now = datetime.now()
print(dt_now.year) # 2026
print(dt_now.month) #4
print(dt_now.day)
print(dt_now.hour)
print(dt_now.minute)
print(dt_now.second)
print(dt_now.microsecond)