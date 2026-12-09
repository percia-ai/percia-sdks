from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.send_talk_message_body_context_extras_count_method import (
    SendTalkMessageBodyContextExtrasCountMethod,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="SendTalkMessageBodyContextExtrasCount")


@_attrs_define
class SendTalkMessageBodyContextExtrasCount:
    """
    Attributes:
        condition_id (str):
        method (SendTalkMessageBodyContextExtrasCountMethod):
        words (str):
        value_max (Union[Unset, float]):
        value_min (Union[Unset, float]):
    """

    condition_id: str
    method: SendTalkMessageBodyContextExtrasCountMethod
    words: str
    value_max: Union[Unset, float] = UNSET
    value_min: Union[Unset, float] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        condition_id = self.condition_id

        method = self.method.value

        words = self.words

        value_max = self.value_max

        value_min = self.value_min

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "conditionId": condition_id,
                "method": method,
                "words": words,
            }
        )
        if value_max is not UNSET:
            field_dict["valueMax"] = value_max
        if value_min is not UNSET:
            field_dict["valueMin"] = value_min

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        condition_id = d.pop("conditionId")

        method = SendTalkMessageBodyContextExtrasCountMethod(d.pop("method"))

        words = d.pop("words")

        value_max = d.pop("valueMax", UNSET)

        value_min = d.pop("valueMin", UNSET)

        send_talk_message_body_context_extras_count = cls(
            condition_id=condition_id,
            method=method,
            words=words,
            value_max=value_max,
            value_min=value_min,
        )

        send_talk_message_body_context_extras_count.additional_properties = d
        return send_talk_message_body_context_extras_count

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
