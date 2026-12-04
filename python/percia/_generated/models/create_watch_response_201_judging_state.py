from enum import Enum


class CreateWatchResponse201JudgingState(str, Enum):
    JUDGE_UNAVAILABLE = "judge_unavailable"
    JUDGING = "judging"
    NOT_RUNNING = "not_running"
    NO_VIDEO = "no_video"
    OVER_BUDGET = "over_budget"
    PAUSED = "paused"
    RESTARTING = "restarting"
    STARTING = "starting"
    UNKNOWN = "unknown"
    WAITING_FOR_CAMERA = "waiting_for_camera"
    WAITING_FOR_CHANGE = "waiting_for_change"

    def __str__(self) -> str:
        return str(self.value)
