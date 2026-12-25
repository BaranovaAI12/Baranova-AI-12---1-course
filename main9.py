import statistics


beds = [ ]

def add_bed():
    for i in range(14):
            bed = int(input("Время сна: "))
            beds.append(bed)
    if statistics.mean(beds) < 7 or statistics.mean(beds) > 9:
        print("Проблемы со сном")
    else:
        print("Сна достаточно")
    print(f"Дисперсия сна: {statistics.variance(beds)}")

add_bed()