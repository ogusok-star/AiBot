from .interface import ITranscriber
from .whisper import WhisperTranscriber as Transcriber


__all__ = (
    "ITranscriber",
    "Transcriber"
)
