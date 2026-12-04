from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.end_talk_mic_hold_body_outcome import EndTalkMicHoldBodyOutcome
from ..types import UNSET, Unset

T = TypeVar("T", bound="EndTalkMicHoldBody")


@_attrs_define
class EndTalkMicHoldBody:
    """
    Attributes:
        outcome (EndTalkMicHoldBodyOutcome):
        seconds (float): How long the mic was held.
        hold_id (Union[Unset, UUID]): From POST /talk/mic/token. Absent when the hold never got a token (microphone
            denied or missing).
    """

    outcome: EndTalkMicHoldBodyOutcome
    seconds: float
    hold_id: Union[Unset, UUID] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        outcome = self.outcome.value

        seconds = self.seconds

        hold_id: Union[Unset, str] = UNSET
        if not isinstance(self.hold_id, Unset):
            hold_id = str(self.hold_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "outcome": outcome,
                "seconds": seconds,
            }
        )
        if hold_id is not UNSET:
            field_dict["holdId"] = hold_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        outcome = EndTalkMicHoldBodyOutcome(d.pop("outcome"))

        seconds = d.pop("seconds")

        _hold_id = d.pop("holdId", UNSET)
        hold_id: Union[Unset, UUID]
        if isinstance(_hold_id, Unset):
            hold_id = UNSET
        else:
            hold_id = UUID(_hold_id)

        end_talk_mic_hold_body = cls(
            outcome=outcome,
            seconds=seconds,
            hold_id=hold_id,
        )

        end_talk_mic_hold_body.additional_properties = d
        return end_talk_mic_hold_body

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
