from abc import ABC, abstractmethod
# Абстракция  - последний принцип ООП
# от него недбзя создать оекст он служит шаблоном для остальных классов

# Абстратный класс
class Notification(ABC):
    @abstractmethod
    def send(self, message):
        pass

# Конкретный класс
class TelegramNotification(Notification):
    def test(self):
        pass
    def send(self, message):
        print(f'Увидомление через TG: {message}')

    def plus(self, number):
        print(number + 100)


class EmailNotification(Notification):
    def test2(self):
        pass

    def send(self, message):
        print(f'Увидомления через e-mail: {message}')

# noti1 = Notification()
# noti1.send('Острожно')

test2 = EmailNotification()
test2.send('hi')

tg_noti1 = TelegramNotification()
tg_noti1.send('Приветик')

num1 = TelegramNotification()
num1.plus(23)




