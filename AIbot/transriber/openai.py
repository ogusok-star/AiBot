from .interface import ITranscriber


class OpenAITranscriber(ITranscriber):
    async def transcribe(self, data: bytes | bytearray) -> str:
        return 'str'