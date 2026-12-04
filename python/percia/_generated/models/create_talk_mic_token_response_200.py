from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateTalkMicTokenResponse200")


@_attrs_define
class CreateTalkMicTokenResponse200:
    """
    Attributes:
        hold_id (Union[Unset, str]):
        max_seconds (Union[Unset, int]):
        speech_model (Union[Unset, str]):
        token (Union[Unset, str]):
        url (Union[Unset, str]):
    """

    hold_id: Union[Unset, str] = UNSET
    max_seconds: Union[Unset, int] = UNSET
    speech_model: Union[Unset, str] = UNSET
    token: Union[Unset, str] = UNSET
    url: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hold_id = self.hold_id

        max_seconds = self.max_seconds

        speech_model = self.speech_model

        token = self.token

        url = self.url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if hold_id is not UNSET:
            field_dict["holdId"] = hold_id
        if max_seconds is not UNSET:
            field_dict["maxSeconds"] = max_seconds
        if speech_model is not UNSET:
            field_dict["speechModel"] = speech_model
        if token is not UNSET:
            field_dict["token"] = token
        if url is not UNSET:
            field_dict["url"] = url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        hold_id = d.pop("holdId", UNSET)

        max_seconds = d.pop("maxSeconds", UNSET)

        speech_model = d.pop("speechModel", UNSET)

        token = d.pop("token", UNSET)

        url = d.pop("url", UNSET)

        create_talk_mic_token_response_200 = cls(
            hold_id=hold_id,
            max_seconds=max_seconds,
            speech_model=speech_model,
            token=token,
            url=url,
        )

        create_talk_mic_token_response_200.additional_properties = d
        return create_talk_mic_token_response_200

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
