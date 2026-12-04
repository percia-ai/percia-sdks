from enum import Enum


class ConfirmTalkActionBodyVia(str, Enum):
    COUNTDOWN = "countdown"
    TAP = "tap"

    def __str__(self) -> str:
        return str(self.value)
