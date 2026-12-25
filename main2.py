import random

def dnd():
    while True:
        num1 = random.randint(1, 20)
        num2 = random.randint(1, 20)
        if num1 == 20 and num2 == 20:
                print("Критическая удача!")
        elif num1 == 1  and num2 == 1:
                print("Критическая неудача!")
        elif num1 + num2 == 40 or num1 + num2 == 3:
                print("Легендарный бросок!")
        else:
                print(f"{num1 + num2}, Итоговый урон: {(num1 + num2) * 2}")
        answer = input("Сыграть еще? (да/нет): ").strip().lower()
        if answer != "да":
                print("Игра окончена")
                break

dnd()