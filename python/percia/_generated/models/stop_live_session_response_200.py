from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="StopLiveSessionResponse200")


@_attrs_define
class StopLiveSessionResponse200:
    """
    Attributes:
        billed_minutes (Union[Unset, int]):
        ended (Union[Unset, bool]):
        spend_usd (Union[Unset, float]):
    """

    billed_minutes: Union[Unset, int] = UNSET
    ended: Union[Unset, bool] = UNSET
    spend_usd: Union[Unset, float] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        billed_minutes = self.billed_minutes

        ended = self.ended

        spend_usd = self.spend_usd

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if billed_minutes is not UNSET:
            field_dict["billedMinutes"] = billed_minutes
        if ended is not UNSET:
            field_dict["ended"] = ended
        if spend_usd is not UNSET:
            field_dict["spendUsd"] = spend_usd

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        billed_minutes = d.pop("billedMinutes", UNSET)

        ended = d.pop("ended", UNSET)

        spend_usd = d.pop("spendUsd", UNSET)

        stop_live_session_response_200 = cls(
            billed_minutes=billed_minutes,
            ended=ended,
            spend_usd=spend_usd,
        )

        stop_live_session_response_200.additional_properties = d
        return stop_live_session_response_200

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
