from abc import ABC, abstractmethod


class ITranscriber(ABC):
    @abstractmethod
    async def transcribe(self, data: bytes | bytearray) -> str:
        """
        Траскодирует переданную аудиозапись в строку
        :param data: аудиозапись
        :return: текстовая расшифровка
        """
        ...
