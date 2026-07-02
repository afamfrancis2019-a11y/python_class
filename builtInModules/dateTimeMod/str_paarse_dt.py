from datetime import datetime

from datetime import datetime

date_string = "25 March, 2025"
print("date_string = ", date_string)

# use strptime() to create date object
date_object = datetime.strptime(date_string, "%d %B, %Y")

print("data_object =", date_object)