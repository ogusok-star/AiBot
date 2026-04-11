import os
from os import getenv
import asyncio
from aiogram import Bot, Dispatcher, Router, F, types
from dotenv import load_dotenv
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove

from main.whisper import transcribe_whisper
from whisper import transcribe_whisper
from pydub import AudioSegment

def convert_ogg_to_wav(input_file, output_file="voice.wav"):
    audio = AudioSegment.from_ogg(input_file)
    audio.export(output_file, format="wav")

load_dotenv()
TOKEN = getenv("BOT_TOKEN")

router = Router()
dp = Dispatcher()
dp.include_router(router)

user_state = {}

@router.message(Command("start"))
async def start(message: types.Message):
    await message.answer(
        "Привет! Я бот для распознавания речи \n\nНажми кнопку ниже",
        reply_markup=main_keybord()
    )

    await message.delete()


@router.message(Command("about"))
async def about(message: types.Message):
    await message.answer("Мой создатель - гений,миллиардер,филантроп ")
    await message.delete()


@router.message(Command("help"))
async def help(message: types.Message):
    await message.answer(
        "Список команд:\n/start\n/about\n/help"
    )
    await message.delete()



@router.message(F.text == "Записать голосовое!")
async def keybord(message: types.Message):
    user_state[message.from_user.id] = "waiting_voice"

    await message.answer(
        "Жду голосовое сообщение ",
        reply_markup=ReplyKeyboardRemove()
    )

    await message.delete()
@router.message(F.voice)
async def handle_voice(message: types.Message, bot: Bot):
    if user_state.get(message.from_user.id) != "waiting_voice":
        await message.answer("Сначала нажми кнопку ")
        return

    user_state[message.from_user.id] = None

    file = await bot.get_file(message.voice.file_id)
    await bot.download_file(file.file_path, "voice.ogg")

    convert_ogg_to_wav("voice.ogg", "voice.wav")

    text = transcribe_whisper("voice.wav")

    await message.answer(f" Расшифровка:\n{text}")
    await message.delete()


@router.message(F.text)
async def none(message: types.Message):
    await message.answer("Неизвестная команда! /help")
    await message.delete()


def main_keybord():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Записать голосовое!")]
        ],
        resize_keyboard=True
    )


async def main():
    bot = Bot(token=TOKEN)
    print("Work")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())