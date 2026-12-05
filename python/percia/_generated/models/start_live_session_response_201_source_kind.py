from enum import Enum


class StartLiveSessionResponse201SourceKind(str, Enum):
    CAMERA = "camera"

    def __str__(self) -> str:
        return str(self.value)
