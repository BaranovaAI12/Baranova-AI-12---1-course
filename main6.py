import datetime

date = datetime.date(2026, 12, 31)
print(date.strftime("%d///%m///%Y"))

now = datetime.datetime.now()
print(now.strftime("%H:%M:%S"))


date1 = datetime.datetime.now()
print(date1.strftime('%d.-%m.-%Y'))
print(date1.strftime('%H::%M::%S'))

