from enum import Enum


class SendTalkMessageBodyContextExtrasCountMethod(str, Enum):
    AUTO = "auto"
    BOX = "box"
    POSE = "pose"
    VLM_BUCKETED = "vlm_bucketed"

    def __str__(self) -> str:
        return str(self.value)
