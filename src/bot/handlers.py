from aiogram import Router
from aiogram.types import Message

from typing import TYPE_CHECKING


if TYPE_CHECKING:
    from google_sheets import ISheetManager


router = Router()

# Дальше идут твои обработчики


@router.message()
async def handle_message(message: Message, sheet_manager: 'ISheetManager'):
    pass
