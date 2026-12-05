from enum import Enum


class StartLiveSessionResponse201Status(str, Enum):
    ENDED = "ended"
    OPEN = "open"

    def __str__(self) -> str:
        return str(self.value)
