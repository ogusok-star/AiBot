"""
Тут происходит проверка вспомогательных систем, инициализация зависимостей и запуск проекта
"""
import asyncio
import os

from aiogram import Bot, Dispatcher

from google_sheets import SheetManager
from bot import DIMiddleware, router
from neuronets import transcribe, identify


async def main():
    sheet_manager = SheetManager()

    bot = Bot(os.getenv('BOT_TOKEN'))
    dp = Dispatcher()

    # Добавляем middleware
    dp.update.middleware(DIMiddleware(
        # Экземпляр класса, отвечающего за работу с гугл-таблицами
        sheet_manager,
        # Функция на транскрибацию
        transcribe,
        # Функция на определение категории
        identify
    ))
    # Подключаем роутер
    dp.include_router(router)

    try:
        # Запускаем бота
        await dp.start_polling(bot)
    except KeyboardInterrupt:
        print('Получил сигнал, завершаю работу')


asyncio.run(main())
