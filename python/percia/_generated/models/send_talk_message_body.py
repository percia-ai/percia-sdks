from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.send_talk_message_body_context import SendTalkMessageBodyContext
    from ..models.send_talk_message_body_history_item import (
        SendTalkMessageBodyHistoryItem,
    )


T = TypeVar("T", bound="SendTalkMessageBody")


@_attrs_define
class SendTalkMessageBody:
    """
    Attributes:
        message (str): What the person typed or said.
        context (Union[Unset, SendTalkMessageBodyContext]): What the page already has: the open draft, the chosen camera
            and the browser's time zone.
        history (Union[Unset, list['SendTalkMessageBodyHistoryItem']]): Earlier texts of this conversation, oldest
            first. Only the last 12 are used; nothing is stored.
    """

    message: str
    context: Union[Unset, "SendTalkMessageBodyContext"] = UNSET
    history: Union[Unset, list["SendTalkMessageBodyHistoryItem"]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        message = self.message

        context: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.context, Unset):
            context = self.context.to_dict()

        history: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.history, Unset):
            history = []
            for history_item_data in self.history:
                history_item = history_item_data.to_dict()
                history.append(history_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "message": message,
            }
        )
        if context is not UNSET:
            field_dict["context"] = context
        if history is not UNSET:
            field_dict["history"] = history

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.send_talk_message_body_context import SendTalkMessageBodyContext
        from ..models.send_talk_message_body_history_item import (
            SendTalkMessageBodyHistoryItem,
        )

        d = dict(src_dict)
        message = d.pop("message")

        _context = d.pop("context", UNSET)
        context: Union[Unset, SendTalkMessageBodyContext]
        if isinstance(_context, Unset):
            context = UNSET
        else:
            context = SendTalkMessageBodyContext.from_dict(_context)

        history = []
        _history = d.pop("history", UNSET)
        for history_item_data in _history or []:
            history_item = SendTalkMessageBodyHistoryItem.from_dict(history_item_data)

            history.append(history_item)

        send_talk_message_body = cls(
            message=message,
            context=context,
            history=history,
        )

        send_talk_message_body.additional_properties = d
        return send_talk_message_body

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
