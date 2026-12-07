"""Улучшите первое домашнее задание с помощью циклов"""
expenditure = 0
count = 0

while count < 7:
    day = int(input('Расход за день: '))
    expenditure += day
    count += 1

print(f'Общая сумма расходов за неделю: {expenditure} сом')
print(f'Средний расход в день: {expenditure // 7} сом')

"""Цвета светофора"""
while True:
    color = input('Введите цвет светофора: ').lower()
    if color == 'выход':
        break
    elif color == 'красный':
        print('Стойте!!!')
    elif color == 'зеленый':
        print('Можете продолжить путь')
    elif color == 'желтый':
        print('Подождите')
    else:
        print('Введено не верное значение, введите цвет светофора (красный, зеленый, желтый)\n'
              'Если хотите завершить программу введите "выход"')







