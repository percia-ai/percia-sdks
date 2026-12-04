import datetime
from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.create_watch_response_201_judging_could_not_check_item_reason import (
    CreateWatchResponse201JudgingCouldNotCheckItemReason,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateWatchResponse201JudgingCouldNotCheckItem")


@_attrs_define
class CreateWatchResponse201JudgingCouldNotCheckItem:
    """
    Attributes:
        condition_id (Union[None, Unset, str]): The condition; null = the whole watch.
        reason (Union[Unset, CreateWatchResponse201JudgingCouldNotCheckItemReason]):
        since (Union[Unset, datetime.datetime]): When the gap began (the report time minus its age).
    """

    condition_id: Union[None, Unset, str] = UNSET
    reason: Union[Unset, CreateWatchResponse201JudgingCouldNotCheckItemReason] = UNSET
    since: Union[Unset, datetime.datetime] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        condition_id: Union[None, Unset, str]
        if isinstance(self.condition_id, Unset):
            condition_id = UNSET
        else:
            condition_id = self.condition_id

        reason: Union[Unset, str] = UNSET
        if not isinstance(self.reason, Unset):
            reason = self.reason.value

        since: Union[Unset, str] = UNSET
        if not isinstance(self.since, Unset):
            since = self.since.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if condition_id is not UNSET:
            field_dict["conditionId"] = condition_id
        if reason is not UNSET:
            field_dict["reason"] = reason
        if since is not UNSET:
            field_dict["since"] = since

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_condition_id(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        condition_id = _parse_condition_id(d.pop("conditionId", UNSET))

        _reason = d.pop("reason", UNSET)
        reason: Union[Unset, CreateWatchResponse201JudgingCouldNotCheckItemReason]
        if isinstance(_reason, Unset):
            reason = UNSET
        else:
            reason = CreateWatchResponse201JudgingCouldNotCheckItemReason(_reason)

        _since = d.pop("since", UNSET)
        since: Union[Unset, datetime.datetime]
        if isinstance(_since, Unset):
            since = UNSET
        else:
            since = isoparse(_since)

        create_watch_response_201_judging_could_not_check_item = cls(
            condition_id=condition_id,
            reason=reason,
            since=since,
        )

        create_watch_response_201_judging_could_not_check_item.additional_properties = d
        return create_watch_response_201_judging_could_not_check_item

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
