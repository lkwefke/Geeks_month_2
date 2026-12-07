# pass это пропуск

class Car:
    pass

class Car:
    # Методы:
    # Initialize - конструктор, инициализатор
    def __init__(self, marka, color):
        self.marka = marka
        self.color = color
        #свойства обекта

    def drive_to(self, destination):
        print(f'Машина {self.marka} едет в сторону: {destination}')




car1 = Car('BMW', 'black')
car2 = Car('Audi', 'red')

car2.drive_to('Токмок')

print(f'Car 1: {car1.color}, {car1.marka}\n'
      f'Car 2: {car2.color}, {car2.marka}')

print(car1.color, car2.color, car1.marka )
print(car1)


""" Задание """
# создать класс для персонажа игры и 1-2 объекта

# class Gamer:
#     def __init__(self, name, sex, level, strong, rasa):
#         self.name = name
#         self.sex = sex
#         self.level = level
#         self.strong = strong
#         self.rasa = rasa
#
# gamer1 = Gamer('Luci', 'female', 7, 123, 'elf')

class Gamer:
    def __init__(self, name, sex, level, strong, rasa, energy):
        self.name = name
        self.sex = sex
        self.level = level
        self.strong = strong
        self.rasa = rasa
        self.energy = energy
        if sex == 'female':
            print('приветствую леди')
        else:
            print('приветствую синьёр')

    def attack(self, a):
        self.energy = self.energy - a



    def notionality(self, nati):
        if nati in ['Kyrgyzstan', 'kazah', 'russ']:
            print('УРААА СООТЕЕЧЕСИВЕННИК')



gamer1 = Gamer('Luci', 'female', 7, 120, 'elf', 100)

gamer1.notionality('russ')
gamer1.attack(5)

print(gamer1.energy)

#
# немного скучно
# чертовски силльно хочетмя српть честпод  очеееееень сиотно  запутывает и все время тараторит их ха этоо\го клонит в сон
# и забыть весьэтот ужас  жесть какая то спасииииите э
# и еще такой уюаикава.щтй голос хочу спать прямо уту и немного хочутю его удас=рить пусть он баотает а я посмплб мржно , почему недьзя таких ==и пользоваться пермионры а=еорорын ни сегт не мввмляь
# го
# спаааааааит спать спасит спасит спаит спаитра у иелгя большики



# честно не знаю что мен делать чертовски сложно и ничего не понятно и хочется спать все больше и больше абвгдежзи