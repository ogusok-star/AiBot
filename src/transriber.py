"""
Тут твоя логика транскрибации
"""

async def transcribe_openai(data: bytes) -> str:
    ...


async def transcribe_whisper(data: bytes) -> str:
    ...


transcribe = transcribe_whisper
