from enum import Enum


class SendTalkMessageBodyContextThingsItemKind(str, Enum):
    EVENT = "event"
    STATE = "state"

    def __str__(self) -> str:
        return str(self.value)
