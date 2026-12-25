import random

def guess():
    num = random.randint(10, 99)
    attempts = 0
    while True:
        num1 = int(input("Какое число загадано: "))
        attempts += 1
        if num > num1:
                print("Больше")
        elif num < num1:
                print("Меньше")
        elif num == num1:
                print(f"Вы угадали, попыток: {attempts}")
                break
guess()