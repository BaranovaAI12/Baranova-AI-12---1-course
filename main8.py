import statistics

times = [  ]

def add_time():
    for i in range(10):
        time = int(input("Время затраченное на дорогу: "))
        times.append(time)
    print(f"Среднее вермя, затраченное на дорогу: {statistics.mean(times)}")
    print(f"Медианное время, затраченное на дорогу: {statistics.median(times)}")  #медианное и среднее время выходит похожим, поэтому нет особой разницы

add_time()




