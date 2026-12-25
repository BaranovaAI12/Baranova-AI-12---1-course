import random

def rnd():
    print(random.random())
rnd()

print(random.randint(10, 20))

def dice():
    print(random.randint(1, 6))
dice()

friuts = ["банан", "яблоко", "апельсин", "мандарин"]
print(random.choice(friuts))

game = ["орел", "решка"]
print(random.choice(game))
