from enum import Enum


class GetLiveSessionResponse200Status(str, Enum):
    ENDED = "ended"
    OPEN = "open"

    def __str__(self) -> str:
        return str(self.value)
