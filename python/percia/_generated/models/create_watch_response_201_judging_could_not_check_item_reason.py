from enum import Enum


class CreateWatchResponse201JudgingCouldNotCheckItemReason(str, Enum):
    AMBIGUOUS_CONDITION = "ambiguous_condition"
    BUDGET_INSUFFICIENT = "budget_insufficient"
    DEGRADED = "degraded"
    LOW_LIGHT = "low_light"
    NEEDS_AUDIO = "needs_audio"
    NEEDS_MULTI_CAMERA = "needs_multi_camera"
    NOT_OBSERVABLE = "not_observable"
    NOT_SUPPORTED_YET = "not_supported_yet"
    NO_CAPABILITY = "no_capability"
    OCCLUDED = "occluded"
    OTHER = "other"
    POLICY_REFUSED = "policy_refused"
    RESOLUTION_INSUFFICIENT = "resolution_insufficient"
    SIGNAL_STALE = "signal_stale"
    TOO_MANY_SUBJECTS = "too_many_subjects"

    def __str__(self) -> str:
        return str(self.value)
