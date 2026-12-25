import datetime

days = int(input('Ввдите дни: '))
fd = datetime.datetime.now().date() + datetime.timedelta(days=days)
print(fd)


event = input('Введите дату в формате дд.мм.гггг: ')
ev = datetime.datetime.strptime(event, '%d.%m.%Y').date()
now = datetime.datetime.now().date()
if  ev > now:
    print(f'осталось: {ev - now} ')
elif ev == now:
    print('Ваше событие сегодня')
elif ev < now:
    print('Событие уже прошло')


event1 = input('Начало события в формате дд.мм.гггг: ')
ev1 = datetime.datetime.strptime(event1, '%d.%m.%Y').date()
event2 = input('Конец события в формате дд.мм.гггг: ')
ev2 = datetime.datetime.strptime(event2, '%d.%m.%Y').date()
if ev1 > ev2:
    print(f'Осталось дней: {ev1 - ev2}')
elif ev1 < ev2:
    print(f'Прошло дней: {ev2 - ev1}')


hb = input('Ваша дата рождения в формате дд.мм.гггг: ')
hb1 = datetime.datetime.strptime(hb, '%d.%m.%Y').date()
noww = datetime.datetime.now().date()
