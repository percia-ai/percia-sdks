from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.confirm_talk_action_body_via import ConfirmTalkActionBodyVia
from ..types import UNSET, Unset

T = TypeVar("T", bound="ConfirmTalkActionBody")


@_attrs_define
class ConfirmTalkActionBody:
    """
    Attributes:
        action (str): The sealed action from a confirm card.
        destinations (Union[Unset, list[str]]): Connected destinations for a new watch.
        engine (Union[Unset, str]): The engine the person chose in the chat or the panel for a new watch (testers only;
            the server checks).
        via (Union[Unset, ConfirmTalkActionBodyVia]): How the person confirmed: a tap (default), or the countdown after
            they asked to start.
    """

    action: str
    destinations: Union[Unset, list[str]] = UNSET
    engine: Union[Unset, str] = UNSET
    via: Union[Unset, ConfirmTalkActionBodyVia] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        action = self.action

        destinations: Union[Unset, list[str]] = UNSET
        if not isinstance(self.destinations, Unset):
            destinations = self.destinations

        engine = self.engine

        via: Union[Unset, str] = UNSET
        if not isinstance(self.via, Unset):
            via = self.via.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "action": action,
            }
        )
        if destinations is not UNSET:
            field_dict["destinations"] = destinations
        if engine is not UNSET:
            field_dict["engine"] = engine
        if via is not UNSET:
            field_dict["via"] = via

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        action = d.pop("action")

        destinations = cast(list[str], d.pop("destinations", UNSET))

        engine = d.pop("engine", UNSET)

        _via = d.pop("via", UNSET)
        via: Union[Unset, ConfirmTalkActionBodyVia]
        if isinstance(_via, Unset):
            via = UNSET
        else:
            via = ConfirmTalkActionBodyVia(_via)

        confirm_talk_action_body = cls(
            action=action,
            destinations=destinations,
            engine=engine,
            via=via,
        )

        confirm_talk_action_body.additional_properties = d
        return confirm_talk_action_body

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
