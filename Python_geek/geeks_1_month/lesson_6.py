# Функция: виды параметров, возвращение данных, виды аргументов
# def - define создает функции
# DRY - don`n

"""Из чего состоит функция?"""

# определение наимование(параментры):
#         тело функции (логика)
#         возвращение результата
#
# вызов функции
# наименование(аргументы)


# def square(length: int, wids: int) -> int:
#     """Принимает длину и ширину, возвращает площадь"""
#     return length * wids
#
# print(square.__doc__)
# print(help(square))

# print(square(6,5))
# print(square(int(input('l: ')), int(input('w: '))))
# data = {}
# for i in range(1, 5):
#     l = int(input('l: '))
#     w = int(input('w: '))
#     print(f'{i}) {square(l, w)}')
#     data[i] = (l,w, l*w)
#
# for k,v in data.items():
#     print(f'{k}: {w}')

# def len1 (iterale):
#     counter = 0
#     for _ in iterale:
#         counter += 1
#     return counter
#
#
# print(len1('python'))

# def sum1(k):
#     sum2 = 0
#     for i in k:
#         sum2 += i
#     return sum2
#
# print(sum1(1))


def sum1 (*args):
    sum2 = 0
    for i in args:
        sum2 += i
    return sum2

# while True:
#     if sum1 == 0:
#         break
#     else:
#         print()

print(sum1(1,2))


def list1 (n1,n2):
    return list(range(n1,n2+1))

print(list1(1,6))

# def some_name(name, surname = 'unknow'): # required positional parameter
#     print(f'name: {name} surname: {surname}')
#
#
# some_name('one', 'surname') #required positional argument
# some_name(surname='tyson', name='mike') # key arguments
# some_name('kesha')

# def plus(*args):
#     return sum(args)
#
# print(plus(5,4,234,4))
#
#
# def menu(**kwargs):
#     return kwargs
#
# mon = menu(eat='sushi', drink='cola')
# print(mon)

