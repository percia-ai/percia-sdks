from enum import Enum


class GetLiveSessionResponse200SourceKind(str, Enum):
    CAMERA = "camera"

    def __str__(self) -> str:
        return str(self.value)
