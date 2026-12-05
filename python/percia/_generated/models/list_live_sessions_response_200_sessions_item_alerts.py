import datetime
from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="ListLiveSessionsResponse200SessionsItemAlerts")


@_attrs_define
class ListLiveSessionsResponse200SessionsItemAlerts:
    """Alerts so far (open sessions).

    Attributes:
        count (Union[Unset, int]):
        last_at (Union[Unset, datetime.datetime]):
    """

    count: Union[Unset, int] = UNSET
    last_at: Union[Unset, datetime.datetime] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        count = self.count

        last_at: Union[Unset, str] = UNSET
        if not isinstance(self.last_at, Unset):
            last_at = self.last_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if count is not UNSET:
            field_dict["count"] = count
        if last_at is not UNSET:
            field_dict["lastAt"] = last_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        count = d.pop("count", UNSET)

        _last_at = d.pop("lastAt", UNSET)
        last_at: Union[Unset, datetime.datetime]
        if isinstance(_last_at, Unset):
            last_at = UNSET
        else:
            last_at = isoparse(_last_at)

        list_live_sessions_response_200_sessions_item_alerts = cls(
            count=count,
            last_at=last_at,
        )

        list_live_sessions_response_200_sessions_item_alerts.additional_properties = d
        return list_live_sessions_response_200_sessions_item_alerts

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
