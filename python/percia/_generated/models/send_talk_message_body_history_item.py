from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.send_talk_message_body_history_item_role import (
    SendTalkMessageBodyHistoryItemRole,
)

T = TypeVar("T", bound="SendTalkMessageBodyHistoryItem")


@_attrs_define
class SendTalkMessageBodyHistoryItem:
    """
    Attributes:
        role (SendTalkMessageBodyHistoryItemRole):
        text (str):
    """

    role: SendTalkMessageBodyHistoryItemRole
    text: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        role = self.role.value

        text = self.text

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "role": role,
                "text": text,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        role = SendTalkMessageBodyHistoryItemRole(d.pop("role"))

        text = d.pop("text")

        send_talk_message_body_history_item = cls(
            role=role,
            text=text,
        )

        send_talk_message_body_history_item.additional_properties = d
        return send_talk_message_body_history_item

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
