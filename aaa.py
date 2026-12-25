import math
def power(num1, num2):
    print(math.pow(num1, num2))
power (5, 2)


def squart(x):
    print(math.sqrt(x))
squart (36)


def circle(R):
    print(f"Длина окружности: {math.pi * R * 2}")
    print(f"Площадь круга: {math.pi * R**2}")
circle (7)


def ceiling(W):
    print(f"Кол-во банок: {math.ceil(W / 2.5)}")
ceiling (5)


def distance(S1, S2):
    print(f"Расстояние между домами: {math.fabs(S1 - S2)}")
distance (7, -5)