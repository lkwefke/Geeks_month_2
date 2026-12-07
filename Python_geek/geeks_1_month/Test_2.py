""" 1 """

r = 'йцукенгшщзхъёфывапролджэячсмитьбю'
e = "qwertyuiop[]|asdfghjkl;'zxcvbnm,."



while True:
    word = input(f'Введите слово: (для выхода нажмите "q")\n').lower()
    result = ""
    i = 0
    if word == 'q':
        break
    for w in word:
        while i < len(r):
            if w == r[i]:
                result += e[i]
                break
            elif w == e[i]:
                result += r[i]
                break
            i += 1
        i = 0

    print(result)





""" 2 """

def discount (test,hw):

    if test == 100 and 76 <= hw <= 80:
        return ('Сумма скидки 5000 сом')

    elif 80 <= test <= 100 and 71 <= hw <= 75:
        return('Сумма скидки 4000 сом')

    elif 80 <= test <= 100 and 65 <= hw <= 70:
        return('Сумма скидки 3000 сом')

    elif 50 <= test <= 79 and 65 <= hw <= 80:
        return('Сумма скидки 2500 сом')

    elif 80 <= test <= 100 and 55 <= hw <= 64: # почему такие баллы за тест ?
        return('Сумма скидки 2000 сом')

    elif 50 <= test <= 79 and 55 <= hw <= 64:
        return('Сумма скидки 1000 сом')

print(discount(100,76))
print(discount(99,75))
print(discount(81,66))
print(discount(79,70))
print(discount(82,56))
print(discount(77,62))

