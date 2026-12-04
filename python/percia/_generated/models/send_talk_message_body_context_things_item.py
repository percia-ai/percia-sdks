from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.send_talk_message_body_context_things_item_kind import (
    SendTalkMessageBodyContextThingsItemKind,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="SendTalkMessageBodyContextThingsItem")


@_attrs_define
class SendTalkMessageBodyContextThingsItem:
    """
    Attributes:
        id (str):
        kind (SendTalkMessageBodyContextThingsItemKind):
        text (str):
        ignore (Union[Unset, list[str]]):
    """

    id: str
    kind: SendTalkMessageBodyContextThingsItemKind
    text: str
    ignore: Union[Unset, list[str]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        kind = self.kind.value

        text = self.text

        ignore: Union[Unset, list[str]] = UNSET
        if not isinstance(self.ignore, Unset):
            ignore = self.ignore

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "kind": kind,
                "text": text,
            }
        )
        if ignore is not UNSET:
            field_dict["ignore"] = ignore

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        kind = SendTalkMessageBodyContextThingsItemKind(d.pop("kind"))

        text = d.pop("text")

        ignore = cast(list[str], d.pop("ignore", UNSET))

        send_talk_message_body_context_things_item = cls(
            id=id,
            kind=kind,
            text=text,
            ignore=ignore,
        )

        send_talk_message_body_context_things_item.additional_properties = d
        return send_talk_message_body_context_things_item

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
