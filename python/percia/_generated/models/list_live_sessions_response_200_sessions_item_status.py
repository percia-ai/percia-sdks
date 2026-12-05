from enum import Enum


class ListLiveSessionsResponse200SessionsItemStatus(str, Enum):
    ENDED = "ended"
    OPEN = "open"

    def __str__(self) -> str:
        return str(self.value)
