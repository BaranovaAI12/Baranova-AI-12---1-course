import statistics


temp = [ -15, -5, 0, 3, -1, 4, 0 ]


print(f"Средняя арифметическая температура: {statistics.mean(temp)}")
print(f"Средняя медианная температура: {statistics.median(temp)}")
print(f"Самая частая температура: {statistics.mode(temp)}")


coff = [ 450, 300, 550, 450, 320, 700, 450, 290, 350, 450, 650, 720, 250, 450]
print(f"средняя цена: {statistics.mean(coff)}")
print(f"медианная цена: {statistics.median(coff)}")
print(f"самая частая цена: {statistics.mode(coff)}")