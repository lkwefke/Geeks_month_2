
class BankAccount:
    def __init__(self, name, balance, secret_code):
        self._name = name
        self.__balance = balance
        self.__secret_code = secret_code
     # геттер
    def get_balance(self):
        return self.__balance

    def get_code(self):
        return self.__secret_code
    #сеттер
    def set_secret_code(self, new_secret_code):
        if len(new_secret_code) < 6:
            print('Слишком короткий')
            return
        self.__secret_code = new_secret_code


    @property
    def balance(self):
        return self.__balance


    @balance.setter
    def balance(self, new_balance):

igor_account = BankAccount('Igor', 10_000, 122345)
print(igor_account._name)
# igor_account.balance = -1_000
igor_account._name = 'Almaz'
print(igor_account._name, igor_account._BankAccount__balance)
print(igor_account.__dict__)
print(igor_account._name, igor_account.balance)

igor_account.__balance = 5000
print(igor_account._name, igor_account.__balance)

print(igor_account.__dict__)

igor_account._BankAccount__balance = 12000 # так делать катиоричнеские НЕЛЬЗЯ
print(igor_account._name, igor_account._BankAccount__balance)
print(igor_account.__dict__)

print(igor_account.get_balance())
print(igor_account.get_code())
igor_account.set_secret_code('qweqwert')
print(igor_account.get_code())

print(igor_account.balance)
# _  - нельзя изменять вне класса
# __ - он искажает само значение и запрещяет к нему доступ




# коровче модно внутри класса но вне класса нельзя но короче он просто дущнит и я не знаю надо бвло протс замолчать зачеееееем ну да похиг все ошибаются
# этот препод мне не праыится и он так сскучно и ужасно все обесняет и все такое
# вешь практически безполезная ведь мне класса ее можно менят но так делать нельзя это не гуманно
# и вооот короче
# не знаю не хочу
# он страннннннныйыыыыййй
#
# reis и print в чем отличие - короче принт просто печатает и продолжанеи даже если значение не правильное а reis польностью останавливает код
# и не идет дальше

