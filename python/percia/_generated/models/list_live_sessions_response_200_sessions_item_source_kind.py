from enum import Enum


class ListLiveSessionsResponse200SessionsItemSourceKind(str, Enum):
    CAMERA = "camera"

    def __str__(self) -> str:
        return str(self.value)
