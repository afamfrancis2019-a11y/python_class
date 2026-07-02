from datetime import datetime

today_date = datetime.now()
str_f_date = today_date.strftime('%Y/%m/%d')
print(str_f_date)

# current date and time
### converting datetime object to string
now = datetime.now()
t = now.strftime("%H::::%M:::::%S")
print("Time:",t)
s1 = now.strftime("%m/%d/%Y, %H:%M:%S")
# mm/dd/YY H:M:S format
print("s1:", s1)
s2 = now.strftime("%d/%m/%Y, %H:%M:%S")
# dd/mm/yy H:M:S format
print("s2:",s2)