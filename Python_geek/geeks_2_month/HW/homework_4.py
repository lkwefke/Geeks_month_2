from abc import ABC, abstractmethod

class File(ABC):

    @abstractmethod
    def open(self):
        pass

    @abstractmethod
    def get_file_info(self):
        pass


class TextFile(File):

    def open(self):
        print('открывает тестовый файл')

    def get_file_info(self):
        print('читаем файл, тип: txt')



class ImageFile(File):

    def open(self):
        print('открываем изоброжение')
        print(r"""
          /\_/\
         ( o.o )
          > ^ <
        """)

    def get_file_info(self):
        print('тип: JPG')



class AudioFile(File):

    def open(self):
        print('Воспроизводим аудиофайл')

    def get_file_info(self):
        print('тип: mp3')



class VideoFile(File):

    def open(self):
        print('Воспроизводим видеофайл')

    def get_file_info(self):
        print('тип: mp4')


# class ArchiveFile(File):
#
#     def open(self):
#         print('Открываем архив')
#
# get_file_info() не реализован
#
# archive = ArchiveFile()
""" Выводит ощибку потому что мы испольтзовали @abstacktmethod на обоих методах следесвенно они оба обязаьельны
и ту метод get_info() осталься нереализованным """


# file = File()
# TypeError: Can't instantiate abstract class File with abstract methods get_file_info, open
""" TypeError, потому что нельзя создавать объекты абстрактного класса """

files = [
    TextFile(),
    ImageFile(),
    AudioFile(),
    VideoFile()
]

for i in files:
    i.open()
    i.get_file_info()