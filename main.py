import datetime as dt

now = dt.datetime.now()
print(now)

today = dt.date.today()
print(today)

new_year = dt.date(2026, 12, 31)
print(new_year)

print(now.year)
print(now.month)
print(now.day)
print(now.hour)
print(now.minute)
print(now.second)
print(now.microsecond)



now = dt.datetime.now()
print(now)

print(f"Сегодня {now.year} год {now.month} месяц {now.day} число")

print(f"Сейчас {now.hour} часов {now.minute} минут {now.second} секунд {now.microsecond} микросекунд")