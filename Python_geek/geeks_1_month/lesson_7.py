# Lambda функции. Обработка исключений

# try:
#     print('k'+45)
# except:
#     print('Найдена ошибка')
# else:
#     print("ошибок нет")
# finally:
#     print('проверка завершена')


counter = 1
data = {}

while counter <=7:
    try:
        exp = int(input(f'enter exp, day {counter}: '))
        data[counter] = exp
        counter += 1

    except:
        print("Вводите только числа: ")

for d,e in data.items():
    print(f'{d}: {e}')

print(f'sum: {sum(data.values())}\n'
      f'avg: {sum(data.values())// len(data)}')


print(f'top exp day: ')


# lambda_func = lambda n1,n2: n1 + n2
#
# print(lambda_func(1,2))

# lambda_word = lambda word: word.title()

# print(lambda_word('car'))

# def def_func(n1,n2):
#     return n1 + n2


# def def_func(word):
#     return word.title()
# def show_words(func, words):
#     for i in words:
#         print(func(i))


# some_words = ['car', 'apple', 'words', 'book']

#
# show_words(def_func, some_words)
# show_words(len, some_words)
# some_words = ['bishkek', 'kyzyl-kiya', 'tokmok', 'kochkor', 'sokuluk']
#
# some_words_sort = sorted(some_words, key=lambda word: 'o' in word)
# print(some_words_sort)
#
# some_words_filter = list(filter(lambda word: 'o' in word))
# print(some_words_filter)
#
# some_words_map = list(map(lambda word: word.upper() + '_city', some_words))
# print(some_words_map)
