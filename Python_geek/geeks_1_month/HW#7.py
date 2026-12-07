""" 1 """
def n_numbers(numbers, x):
    return x, sorted(numbers, key=lambda i: abs(i - x))

print(n_numbers([1, 5, 8, 12, 15], 10))


""" 2 """

month_1 = ['Овен', 'Телец', 'Близнецы', 'Рак', 'Лев', 'Дева', 'Весы', 'Скорпион', 'Стрелец', 'Козерог', 'Водолей', 'Рыбы']
i = 0

while i < 12:
    try:
        day = int(input('Введите день рождения: '))
        month = int(input('Введите месяц рождения: '))

        if not 1 <= month <= 12:
            print('Некорректный месяц')
        elif not 1 <= day <= 31:
            print('Некорректный день')
        else:
            if month == 2:
                max_day = 29
            elif month in (4, 6, 9, 11):
                max_day = 30
            else:
                max_day = 31

            if day > max_day:
                print('День не соответствует месяцу')
            else:
                if (day >= 21 and month == 3) or (day <= 20 and month == 4):
                    i = 0
                elif (day >= 21 and month == 4) or (day <= 21 and month == 5):
                    i = 1
                elif (day >= 22 and month == 5) or (day <= 21 and month == 6):
                    i = 2
                elif (day >= 22 and month == 6) or (day <= 22 and month == 7):
                    i = 3
                elif (day >= 23 and month == 7) or (day <= 21 and month == 8):
                    i = 4
                elif (day >= 22 and month == 8) or (day <= 23 and month == 9):
                    i = 5
                elif (day >= 24 and month == 9) or (day <= 23 and month == 10):
                    i = 6
                elif (day >= 24 and month == 10) or (day <= 22 and month == 11):
                    i = 7
                elif (day >= 23 and month == 11) or (day <= 22 and month == 12):
                    i = 8
                elif (day >= 23 and month == 12) or (day <= 20 and month == 1):
                    i = 9
                elif (day >= 21 and month == 1) or (day <= 19 and month == 2):
                    i = 10
                elif (day >= 20 and month == 2) or (day <= 20 and month == 3):
                    i = 11

                print(f'Ваш знак зодиака: {month_1[i]}')

    except:
        print('Ошибка! Введите число.')



    i += 1







