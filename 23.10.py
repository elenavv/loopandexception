'''
Циклы - набор повторяющихся действий
while условие:
    действие1

for x in range(0,10,1):
    действие1
'''

#1 - start    6 - end не включая 6     1 - step
for x in range(1,6,1):
    print(f"x = {x}")

print()
#Цикл со счетчиком. Переменная number показывает сколько раз выполнился
#цикл
number1 = 1
while number1<=5:
    print(f"{number1}")
    number1 = number1+1





'''
Исключение - try...except убирают критическую ошибку
'''
try:
    num3 = float(input("Введите 1ое число: "))
    num4 = int(input("Введите 2ое число: "))
    print(num3+num4)
except ValueError:
#except ZeroDivisionError:
#except:
    print("You need input integer number")




try:
    num1=5
    num2=0
    print(num1/num2)
except:
    print("You need change the second value")
