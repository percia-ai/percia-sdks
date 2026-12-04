from enum import Enum


class EndTalkMicHoldBodyOutcome(str, Enum):
    CANCELLED = "cancelled"
    CONNECT_FAILED = "connect_failed"
    MAX_LENGTH = "max_length"
    MIC_DENIED = "mic_denied"
    MIC_MISSING = "mic_missing"
    NO_SPEECH = "no_speech"
    OK = "ok"
    STREAM_ERROR = "stream_error"

    def __str__(self) -> str:
        return str(self.value)
