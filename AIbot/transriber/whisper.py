import asyncio
from AIbot.transriber.interface import ITranscriber


class WhisperTranscriber(ITranscriber):
    async def transcribe(self, data: bytes | bytearray) -> str:
        # Что-то делает
        await asyncio.sleep(10)