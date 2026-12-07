data_tuple = ('h', 6.13, 'C', 'e', 'T', True, 'k', 'e', 3, 'e', 1, 'g')
letters = []
numbers = []

for i in data_tuple:
    if type(i) == str:
        letters.append(i)
    else:
        numbers.append(i)

numbers.remove(True)
numbers.remove(6.13)

letters.append(True)

numbers.sort()
numbers.insert(1, 2)

numbers = [i**2 for i in numbers]

letters.reverse()
letters[1] = letters[1].title()
letters[-2] = letters[-2].lower()

letters = tuple(letters)
numbers = tuple(numbers)


print(letters)
print(numbers)