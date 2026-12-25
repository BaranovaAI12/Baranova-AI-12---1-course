def double (number):
    return number * 2
result = double(4)
print (result)




def average (a, b, c):
    return (a + b + c) / 3
print (average (7, 15, 8))




def is_even (number):
    return number % 2 == 0
number = 7
if is_even(number):
    print ("четное")
else:
    print ("нечетное")




def max_of_two (a, b):
    if a > b:
        return a
    elif a < b:
        return b
print (max_of_two (41, 5))