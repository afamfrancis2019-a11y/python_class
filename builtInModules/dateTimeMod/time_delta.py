from datetime import datetime, timedelta

#Creating datetime object
dt_obj1 = datetime(2020, 3, 19, 12, 45, 30, 1000)
dt_obj2 = datetime(2000, 3, 19, 12, 45, 30, 1000)
dt_diff = dt_obj1 - dt_obj2
print(dt_diff) # 7300 days, 0:00:00:000000

#Creating timedelta object
dt_obj3= timedelta(2020,3, 19, 6, 4, 30, 234)
dt_obj4= timedelta(2000, 3, 19, 10, 15, 30, 754)
dt_diffres = dt_obj3 - dt_obj4
print(dt_diffres)

t1 = timedelta(weeks = 2, days = 5, hours = 1, seconds = 33)
t2 = timedelta(days= 4, hours = 11, minutes = 4, seconds = 54)

t3 = t1 - t2