# Логистические типы данных, Операторы: условие, сравнение , логические.

"""Операторы условий"""

tem = int(input('enter temp: '))

if tem >= -40 and tem <= 0:
    print('Холодно')
elif tem >= 1 and tem <=10:
    print('Прохладно')
elif tem >= 11 and tem <= 20:
    print('Тепло')
elif 21 <= tem <= 40:
    print('Жарко')
else:
    print(f'Не выходите на улицу! Иначе либо сгорите либо получите обморожение! Сейчас ({tem}) градусов')


# age = int(input('enter age: '))
# if age >=1 and age <= 120:
#     if age >= 18:
#         print('Совершеннолетний')
#     else:
#         print(f'Несовершеннолетний \nосталось ({18-age}) лет!')
# else:
#     print('Некорректное значение')


# time = input('enter time: ').lower()
#
# if time == 'morning' or time == 'утро':
#     print('Good morning')
# elif time == 'day' or time == 'день':
#     print('Good afternoon')
# elif time == 'evening' or time == 'вечер':
#     print('Good evening')
# else:
#     print('Hello')