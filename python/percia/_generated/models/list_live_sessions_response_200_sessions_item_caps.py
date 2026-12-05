from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ListLiveSessionsResponse200SessionsItemCaps")


@_attrs_define
class ListLiveSessionsResponse200SessionsItemCaps:
    """
    Attributes:
        idle_timeout_s (Union[Unset, int]):
        max_duration_s (Union[Unset, int]):
        max_spend_usd (Union[Unset, float]):
    """

    idle_timeout_s: Union[Unset, int] = UNSET
    max_duration_s: Union[Unset, int] = UNSET
    max_spend_usd: Union[Unset, float] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        idle_timeout_s = self.idle_timeout_s

        max_duration_s = self.max_duration_s

        max_spend_usd = self.max_spend_usd

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if idle_timeout_s is not UNSET:
            field_dict["idleTimeoutS"] = idle_timeout_s
        if max_duration_s is not UNSET:
            field_dict["maxDurationS"] = max_duration_s
        if max_spend_usd is not UNSET:
            field_dict["maxSpendUsd"] = max_spend_usd

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        idle_timeout_s = d.pop("idleTimeoutS", UNSET)

        max_duration_s = d.pop("maxDurationS", UNSET)

        max_spend_usd = d.pop("maxSpendUsd", UNSET)

        list_live_sessions_response_200_sessions_item_caps = cls(
            idle_timeout_s=idle_timeout_s,
            max_duration_s=max_duration_s,
            max_spend_usd=max_spend_usd,
        )

        list_live_sessions_response_200_sessions_item_caps.additional_properties = d
        return list_live_sessions_response_200_sessions_item_caps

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
