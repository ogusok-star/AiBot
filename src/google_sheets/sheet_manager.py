from .isheet_manager import ISheetManager, PermissionDenied


class SheetManager(ISheetManager):
    async def write_line(self, *args) -> None:
        """
        Тут какая-то реализация
        :param args:
        :return:
        """
        pass

    async def create_list(self, list_name: str) -> None:
        pass
