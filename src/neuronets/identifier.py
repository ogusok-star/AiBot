"""
Тут твоя логика определения категории
"""
from enum import Enum


class CategoryTypes(Enum):
    INVESTMENTS = 'Инвестиции'



async def identify_openai(request: str) -> CategoryTypes:
    pass


async def identify_whisper(request: str) -> CategoryTypes:
    pass


identify = identify_whisper

