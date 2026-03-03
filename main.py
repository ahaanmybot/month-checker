import datetime

now = datetime.datetime.now()
month_number = now.month
month_name = now.strftime("%B")

print("Month number:", month_number)
print("Month name:", month_name)