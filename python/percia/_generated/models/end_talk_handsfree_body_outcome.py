from enum import Enum


class EndTalkHandsfreeBodyOutcome(str, Enum):
    CONNECT_FAILED = "connect_failed"
    ENDED = "ended"
    HIDDEN = "hidden"
    LEFT = "left"
    MAX_LENGTH = "max_length"
    MIC_FAILED = "mic_failed"
    SILENCE = "silence"
    STREAM_ERROR = "stream_error"

    def __str__(self) -> str:
        return str(self.value)
