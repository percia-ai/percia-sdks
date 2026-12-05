import datetime
from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    TypeVar,
    Union,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.start_live_session_response_201_ended_reason import (
    StartLiveSessionResponse201EndedReason,
)
from ..models.start_live_session_response_201_source_kind import (
    StartLiveSessionResponse201SourceKind,
)
from ..models.start_live_session_response_201_status import (
    StartLiveSessionResponse201Status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.start_live_session_response_201_alerts import (
        StartLiveSessionResponse201Alerts,
    )
    from ..models.start_live_session_response_201_caps import (
        StartLiveSessionResponse201Caps,
    )


T = TypeVar("T", bound="StartLiveSessionResponse201")


@_attrs_define
class StartLiveSessionResponse201:
    """
    Attributes:
        alert_clips (Union[Unset, bool]): Whether an alert carries a 4 second clip as well as a picture.
        alerts (Union[Unset, StartLiveSessionResponse201Alerts]): Alerts so far (open sessions).
        billed_minutes (Union[Unset, int]): Always 0 while Live is free in the Beta.
        capabilities (Union[Unset, list[str]]):
        caps (Union[Unset, StartLiveSessionResponse201Caps]):
        ended_reason (Union[Unset, StartLiveSessionResponse201EndedReason]): Why it ended, once it did.
        seconds_open (Union[Unset, int]):
        session_id (Union[Unset, str]):
        source_kind (Union[Unset, StartLiveSessionResponse201SourceKind]): Always `camera` through the API.
        spend_usd (Union[Unset, float]): What the session cost so far (answers and alert checks), at most
            `caps.maxSpendUsd`.
        started_at (Union[Unset, datetime.datetime]):
        status (Union[Unset, StartLiveSessionResponse201Status]):
    """

    alert_clips: Union[Unset, bool] = UNSET
    alerts: Union[Unset, "StartLiveSessionResponse201Alerts"] = UNSET
    billed_minutes: Union[Unset, int] = UNSET
    capabilities: Union[Unset, list[str]] = UNSET
    caps: Union[Unset, "StartLiveSessionResponse201Caps"] = UNSET
    ended_reason: Union[Unset, StartLiveSessionResponse201EndedReason] = UNSET
    seconds_open: Union[Unset, int] = UNSET
    session_id: Union[Unset, str] = UNSET
    source_kind: Union[Unset, StartLiveSessionResponse201SourceKind] = UNSET
    spend_usd: Union[Unset, float] = UNSET
    started_at: Union[Unset, datetime.datetime] = UNSET
    status: Union[Unset, StartLiveSessionResponse201Status] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        alert_clips = self.alert_clips

        alerts: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.alerts, Unset):
            alerts = self.alerts.to_dict()

        billed_minutes = self.billed_minutes

        capabilities: Union[Unset, list[str]] = UNSET
        if not isinstance(self.capabilities, Unset):
            capabilities = self.capabilities

        caps: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.caps, Unset):
            caps = self.caps.to_dict()

        ended_reason: Union[Unset, str] = UNSET
        if not isinstance(self.ended_reason, Unset):
            ended_reason = self.ended_reason.value

        seconds_open = self.seconds_open

        session_id = self.session_id

        source_kind: Union[Unset, str] = UNSET
        if not isinstance(self.source_kind, Unset):
            source_kind = self.source_kind.value

        spend_usd = self.spend_usd

        started_at: Union[Unset, str] = UNSET
        if not isinstance(self.started_at, Unset):
            started_at = self.started_at.isoformat()

        status: Union[Unset, str] = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if alert_clips is not UNSET:
            field_dict["alertClips"] = alert_clips
        if alerts is not UNSET:
            field_dict["alerts"] = alerts
        if billed_minutes is not UNSET:
            field_dict["billedMinutes"] = billed_minutes
        if capabilities is not UNSET:
            field_dict["capabilities"] = capabilities
        if caps is not UNSET:
            field_dict["caps"] = caps
        if ended_reason is not UNSET:
            field_dict["endedReason"] = ended_reason
        if seconds_open is not UNSET:
            field_dict["secondsOpen"] = seconds_open
        if session_id is not UNSET:
            field_dict["sessionId"] = session_id
        if source_kind is not UNSET:
            field_dict["sourceKind"] = source_kind
        if spend_usd is not UNSET:
            field_dict["spendUsd"] = spend_usd
        if started_at is not UNSET:
            field_dict["startedAt"] = started_at
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.start_live_session_response_201_alerts import (
            StartLiveSessionResponse201Alerts,
        )
        from ..models.start_live_session_response_201_caps import (
            StartLiveSessionResponse201Caps,
        )

        d = dict(src_dict)
        alert_clips = d.pop("alertClips", UNSET)

        _alerts = d.pop("alerts", UNSET)
        alerts: Union[Unset, StartLiveSessionResponse201Alerts]
        if isinstance(_alerts, Unset):
            alerts = UNSET
        else:
            alerts = StartLiveSessionResponse201Alerts.from_dict(_alerts)

        billed_minutes = d.pop("billedMinutes", UNSET)

        capabilities = cast(list[str], d.pop("capabilities", UNSET))

        _caps = d.pop("caps", UNSET)
        caps: Union[Unset, StartLiveSessionResponse201Caps]
        if isinstance(_caps, Unset):
            caps = UNSET
        else:
            caps = StartLiveSessionResponse201Caps.from_dict(_caps)

        _ended_reason = d.pop("endedReason", UNSET)
        ended_reason: Union[Unset, StartLiveSessionResponse201EndedReason]
        if isinstance(_ended_reason, Unset):
            ended_reason = UNSET
        else:
            ended_reason = StartLiveSessionResponse201EndedReason(_ended_reason)

        seconds_open = d.pop("secondsOpen", UNSET)

        session_id = d.pop("sessionId", UNSET)

        _source_kind = d.pop("sourceKind", UNSET)
        source_kind: Union[Unset, StartLiveSessionResponse201SourceKind]
        if isinstance(_source_kind, Unset):
            source_kind = UNSET
        else:
            source_kind = StartLiveSessionResponse201SourceKind(_source_kind)

        spend_usd = d.pop("spendUsd", UNSET)

        _started_at = d.pop("startedAt", UNSET)
        started_at: Union[Unset, datetime.datetime]
        if isinstance(_started_at, Unset):
            started_at = UNSET
        else:
            started_at = isoparse(_started_at)

        _status = d.pop("status", UNSET)
        status: Union[Unset, StartLiveSessionResponse201Status]
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = StartLiveSessionResponse201Status(_status)

        start_live_session_response_201 = cls(
            alert_clips=alert_clips,
            alerts=alerts,
            billed_minutes=billed_minutes,
            capabilities=capabilities,
            caps=caps,
            ended_reason=ended_reason,
            seconds_open=seconds_open,
            session_id=session_id,
            source_kind=source_kind,
            spend_usd=spend_usd,
            started_at=started_at,
            status=status,
        )

        start_live_session_response_201.additional_properties = d
        return start_live_session_response_201

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
