


while True:
        word = input('Введите слово: ').lower()
        counter = 0
        vowel_letters = 0
        consonant_letters = 0
        if word == '911':
                break
        else:
            for i in word:
                    counter += 1
                    if i in 'аеёиоуыэюяaeiouy':
                            vowel_letters += 1
                    else:
                            consonant_letters += 1

            print(f'Количество букв: {counter}\n'
                  f'Согласных букв: {consonant_letters}\n'
                  f'Гласных букв: {vowel_letters}\n'
                  f'Гласные/Согласные: {round(vowel_letters / counter * 100, 2)}% / {round(consonant_letters / counter * 100, 2)}% \n'
                  f'Если хотите остановить цикл введите: 911')


