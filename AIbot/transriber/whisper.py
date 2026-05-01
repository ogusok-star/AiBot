import asyncio
from .interface import ITranscriber


class WhisperTranscriber(ITranscriber):
    async def transcribe(self, data: bytes | bytearray) -> str:
        # Что-то делает
        await asyncio.sleep(10)
        return 'str'
