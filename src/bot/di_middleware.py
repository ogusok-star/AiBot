from aiogram import BaseMiddleware
from typing import TYPE_CHECKING


if TYPE_CHECKING:
    from google_sheets import ISheetManager


class DIMiddleware(BaseMiddleware):
    """
    Класс для инжекта зависимостей в handler'ы
    """
    def __init__(self, sheet_manager: 'ISheetManager'):
        """
        Сюда ты из main'а передаёшь все нужные тебе зависимости
        """
        self.sheet_manager = sheet_manager

    async def __call__(self, handler, event, data):
        """
        Тут ты можешь засунуть зависимости в словарь data и получить в handler'е
        """
        data['sheet_manager'] = self.sheet_manager
        return await handler(event, data)
