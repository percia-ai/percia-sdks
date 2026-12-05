from enum import Enum


class ListLiveSessionEventsResponse200EventsItemType(str, Enum):
    LIVE_ALERT = "live.alert"
    LIVE_ANSWER = "live.answer"
    LIVE_BUDGET_WARNING = "live.budget_warning"
    LIVE_ENDED = "live.ended"
    LIVE_ITEM = "live.item"

    def __str__(self) -> str:
        return str(self.value)
