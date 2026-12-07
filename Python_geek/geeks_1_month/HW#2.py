day = int(input('Введите день рождения: '))
month = int(input('Введите месяц рождения: '))

if not 0 < month <= 12:
    print('Некорректный месяц, введите число от 1 до 12')

if not 0 < day <= 31:
    print('Некорректный день, введите число от 1 до 31')

elif 0 < month <= 12:
    if month == 2:
        max_day = 29
    elif month == 4 or month == 6 or month == 9 or month == 11:
        max_day = 30
    else:
        max_day = 31

    if day > max_day:
        print('День не соответствует месяцу')

    else:
        if (day >= 21 and month == 3) or (day <= 20 and month == 4):
            print('Ваш знак зодиака: Овен')
        elif (day >= 21  and month == 4) or (day <= 21 and month == 5):
            print('Ваш знак зодиака: Телец')
        elif (day >= 22 and month == 5) or (day <= 21 and month == 6):
            print('Ваш знак зодиака: Близнецы')
        elif (day >= 22 and month == 6) or (day <= 22 and month == 7):
            print('Ваш знак зодиака: Рак')
        elif (day >= 23 and month == 7) or (day <= 21 and month == 8):
            print('Ваш знак зодиака: Лев')
        elif (day >= 22 and month == 8) or (day <= 23 and month == 9):
            print('Ваш знак зодиака: Дева')
        elif (day >= 24 and month == 9) or (day <= 23 and month == 10):
            print('Ваш знак зодиака: Весы')
        elif (day >= 24 and month == 10) or (day <= 22 and month == 11):
            print('Ваш знак зодиака: Скорпион')
        elif (day >= 23 and month == 11) or (day <= 22 and month == 12):
            print('Ваш знак зодиака: Стрелец')
        elif (day >= 23 and month == 12) or (day <= 20 and month == 1):
            print('Ваш знак зодиака: Козерог')
        elif (day >= 21 and month == 1) or (day <= 19 and month == 2):
            print('Ваш знак зодиака: Водолей')
        elif (day >= 20 and month == 2) or (day <= 20 and month == 3):
            print('Ваш знак зодиака: Рыбы')

