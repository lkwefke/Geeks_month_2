class Person:

    def __init__(self, name, birth_date, occupation, higher_education):
        self.name = name
        self.birth_date = birth_date
        self.occupation = occupation
        self.higher_education = higher_education

    def introduce(self):
        education = 'есть' if self.higher_education else 'нет'

        print(f'Меня зовут {self.name}, я родился(ась) {self.birth_date}, '
              f'по профессии {self.occupation}, высшего образования {education}')


# Класс Classmate
class Classmate(Person):

    def __init__(self, name, birth_date, occupation, higher_education, group_name):
        super().__init__(name, birth_date, occupation, higher_education)
        self.group_name = group_name

    def introduce(self):
        education = 'есть' if self.higher_education else 'нет'

        print(f'Привет, меня зовут {self.name}, я одноклассник Байэля, '
              f'я родился(ась) {self.birth_date}, работаю {self.occupation}, '
              f'учусь в группе {self.group_name}, высшего образования {education}')


# Класс Friend
class Friend(Person):

    def __init__(self, name, birth_date, occupation, higher_education, hobby):
        super().__init__(name, birth_date, occupation, higher_education)
        self.hobby = hobby

    def introduce(self):
        education = 'есть' if self.higher_education else 'нет'

        print(f'Привет, меня зовут {self.name}, я друг Байэля, '
              f'я родился(ась) {self.birth_date}, работаю {self.occupation}, '
              f'моё хобби — {self.hobby}, высшего образования {education}')


# Класс BestFriend
class BestFriend(Friend):

    def __init__(self, name, birth_date, occupation, higher_education, hobby, shared_memory):
        super().__init__(name, birth_date, occupation, higher_education, hobby)
        self.shared_memory = shared_memory

    def introduce(self):
        super().introduce()
        print(f'Наше общее воспоминание: {self.shared_memory}')


# Создание объектов Person
person1 = Person('Алия', '04/02/2006', 'программист', True)


# Создание объектов Classmate
classmate1 = Classmate('Элзар', '12/12/1987', 'дизайнер', False, 'Python')
classmate2 = Classmate('Нагима', '27/09/2002', 'механик', True, 'Группа 1')


# Создание объектов Friend
friend1 = Friend('Азамат', '15/05/2000', 'врач', True, 'футбол')
friend2 = Friend('Айжан', '10/08/2001', 'учитель', True, 'рисование')


# Создание объекта BestFriend
best_friend = BestFriend(
    'Бектур',
    '05/12/2000',
    'программист',
    True,
    'футбол',
    'Наша первая совместная поездка'
)


# Дополнительное задание 1 — все объекты в одном списке
people = [person1, classmate1, classmate2, friend1, friend2, best_friend]

for person in people:
    person.introduce()
    print('_' * 50)