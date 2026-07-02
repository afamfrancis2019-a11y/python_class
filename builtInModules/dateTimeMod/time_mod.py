from datetime import time


#### Creating time object
# time(hour, minute, second, microsecond)

user_tm = time(12, 45, 30, 1000) #time (hour, minute, second, microsecond)
print(user_tm)
emp_tm = time(hour=12, minute=45, second=30, microsecond=1000)
print(emp_tm)

#### Getting hour, minute, second, microsecond from time objects
print(user_tm.hour)
print(user_tm.minute)
print(user_tm.second)
print(user_tm.microsecond)