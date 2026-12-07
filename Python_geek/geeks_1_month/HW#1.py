# # Д/З №1
# # Написать программу для вычисления расходов за неделю.
# # Расход каждого дня недели должен вводиться пользователем по запросу программы (input), на каждый отдельный день должна быть отдельная переменная.
# # Вывести общую сумму расходов.
# # Вывести средний расход в день. (средний расход должен быть в целом числе)
#
#
# mon = int(input('Расход за понедельник: '))
# tue = int(input('Расход за вторник: '))
# wed = int(input('Расход за среду: '))
# thu = int(input('Расход за четверг: '))
# fri = int(input('Расход за пятницу: '))
# sat = int(input('Расход за субботу: '))
# sun = int(input('Расход за воскресенье: '))
#
# total_expenditure = mon + tue + wed + thu + fri + sat + sun
#
# average_expenditure = total_expenditure // 7
#
# print ('Общая сумма расходов за неделю: ', total_expenditure)
# print ('Средний расход в день: ', average_expenditure)
#
#
# if 0 <= total_expenditure <= 1000:
#     print('Мало')
# elif 1001 <= total_expenditure <= 5000:
#     print('Средняя трата')
# else:
#     print('Много')




for i in range(1, 10+1):
    if i > 7:
        print(i)
    else:
        print(False)