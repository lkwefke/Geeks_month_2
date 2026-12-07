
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




person1 = Person('Алия', '04/02/2006', 'программист', True)
person2 = Person('Элзар', '12/12/1987', 'дизайнер-интерьера', False)
person3 = Person('Нагима', '27/09/2002', 'механик', True)

person1.introduce()
person2.introduce()
person3.introduce()