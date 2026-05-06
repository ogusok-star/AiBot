from abc import ABC, abstractmethod


class SheetException(Exception):
    pass


class PermissionDenied(SheetException):
    pass


class ISheetManager(ABC):
    @abstractmethod
    async def write_line(self, *args) -> None:
        """
        Записывает в строку переаднные аргумент
        :param args:
        :return:
        :raises PermissionDenied:
        """
