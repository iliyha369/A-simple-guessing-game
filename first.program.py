# Проект числовая угадайка от 1 до 100
from math import *
from random import *

def is_valid(n):
    if number.isdigit() == True and 0 < int(n) <= 100:
        return True
    else:
        return False
    
digit = randint(1, 100)
print("Добро пожаловать в числовую угадайку")
print("Введите число:")
number = input()

otvet = 0
if is_valid(number) == True: 
    while otvet != 1:
        if int(number) < digit:
            print("Ваше число меньше загаданного, попробуйте еще разок")
            number = int(input())
        elif number > digit:
            print("Ваше число больше загаданного, попробуйте еще разок")
            number = int(input())
        else:
            print("Вы угадали, поздравляем!")
            otvet += 1
else:
    print("А может быть все-таки введем целое число от 1 до 100?")
