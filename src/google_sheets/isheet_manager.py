from abc import ABC, abstractmethod


class SheetException(Exception):
    pass


class PermissionDenied(SheetException):
    pass


class ISheetManager(ABC):
    @abstractmethod
    async def create_list(self, list_name: str) -> None:
        """
        Создаёт новый лист в таблице
        :param list_name:
        :return:
        """

    @abstractmethod
    async def write_line(self, *args) -> None:
        """
        Записывает в строку переаднные аргумент
        :param args:
        :return:
        :raises PermissionDenied:
        """
