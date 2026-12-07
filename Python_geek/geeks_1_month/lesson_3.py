# Операторы: принадлежность, назначения. Циклы.



""" Цикл For """
# number = int(input('enter number: '))
#
# for i in range(1,11):
#     print(f'{number} * {i} = {number * i}')

word = 'KYRGYZSTAN'
for letter in word:
    # if letter == 'Z':
    #     break
    # if letter in 'YR':
    #     continue
    print(letter)

""" Цикл While """

while True:
    time = input('enter time: ').lower()
    if time in ('stop', 'выход'):
        break
    if time == 'morning' or time == 'утро':
        print('Good morning')
    elif time == 'day' or time == 'день':
        print('Good afternoon')
    elif time == 'evening' or time == 'вечер':
        print('Good evening')
    else:
        print('Hello')

# counter = 0
# while counter < 50:
#     counter += 1
#     if counter == 30:
#         break
#     if counter in range (15,21):
#         continue
#     print('Hello word', counter)

# counter = 0
# while counter < 5:
#     counter += 1
#     number = int(input('Введите число: '))

# counter = 5
# total = 0
# while counter > 0:
#     number = int(input('Введите число: '))
#     total += number
#     counter -= 1
#     if total > 200:
#         break
#     print(total)




""" Оператор назначения """
# number = 5
# print(number)
#
# number +=3
# number **= 2
# number //= 2
# print(number)
#
# word = 'geeks'
# word += 'bishkek'
# word *= 2
# print(word)


""" Оператор принадлежности in """
# print('p' in 'python')
# print('q' in 'python')
#
# print(2 in range(1,6))
# print(12 in range(1,6))
