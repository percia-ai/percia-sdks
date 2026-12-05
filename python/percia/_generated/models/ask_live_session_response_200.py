from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AskLiveSessionResponse200")


@_attrs_define
class AskLiveSessionResponse200:
    """
    Attributes:
        answer (Union[Unset, str]):
        cost_usd (Union[Unset, float]): The session's spend so far.
        keyframe_id (Union[None, Unset, str]):
        keyframe_url (Union[None, Unset, str]): Signed link, ten minutes.
    """

    answer: Union[Unset, str] = UNSET
    cost_usd: Union[Unset, float] = UNSET
    keyframe_id: Union[None, Unset, str] = UNSET
    keyframe_url: Union[None, Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        answer = self.answer

        cost_usd = self.cost_usd

        keyframe_id: Union[None, Unset, str]
        if isinstance(self.keyframe_id, Unset):
            keyframe_id = UNSET
        else:
            keyframe_id = self.keyframe_id

        keyframe_url: Union[None, Unset, str]
        if isinstance(self.keyframe_url, Unset):
            keyframe_url = UNSET
        else:
            keyframe_url = self.keyframe_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if answer is not UNSET:
            field_dict["answer"] = answer
        if cost_usd is not UNSET:
            field_dict["costUsd"] = cost_usd
        if keyframe_id is not UNSET:
            field_dict["keyframeId"] = keyframe_id
        if keyframe_url is not UNSET:
            field_dict["keyframeUrl"] = keyframe_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        answer = d.pop("answer", UNSET)

        cost_usd = d.pop("costUsd", UNSET)

        def _parse_keyframe_id(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        keyframe_id = _parse_keyframe_id(d.pop("keyframeId", UNSET))

        def _parse_keyframe_url(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        keyframe_url = _parse_keyframe_url(d.pop("keyframeUrl", UNSET))

        ask_live_session_response_200 = cls(
            answer=answer,
            cost_usd=cost_usd,
            keyframe_id=keyframe_id,
            keyframe_url=keyframe_url,
        )

        ask_live_session_response_200.additional_properties = d
        return ask_live_session_response_200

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
