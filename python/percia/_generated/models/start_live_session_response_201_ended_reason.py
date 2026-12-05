from enum import Enum


class StartLiveSessionResponse201EndedReason(str, Enum):
    IDLE = "idle"
    MAX_DURATION = "max_duration"
    MAX_SPEND = "max_spend"
    START_FAILED = "start_failed"
    UNAVAILABLE = "unavailable"
    USER = "user"

    def __str__(self) -> str:
        return str(self.value)
