from datetime import date
###Creating date object
# date(year, month, day)
my_dob = date(2000, 3, 19)
print(my_dob) #2000-03-19

###Creating date object using today() method
today = date.today()
print(today)

###Creating date from time stamp
date_time_stamp = date.fromtimestamp(13245675445)
print(date_time_stamp) # 2390-06-06

### Getting year, month, day from date object
today = date.today()
print(today.year) #2000
print(today.month) #3
print(today.day) #19

### Getting weekday from date object
today  = date.today()
print(today.weekday()) #4