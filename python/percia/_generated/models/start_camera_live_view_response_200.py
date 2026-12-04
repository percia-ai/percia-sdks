import datetime
from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="StartCameraLiveViewResponse200")


@_attrs_define
class StartCameraLiveViewResponse200:
    """
    Attributes:
        expires_at (Union[Unset, datetime.datetime]):
        token (Union[Unset, str]):
        whep_url (Union[Unset, str]):
    """

    expires_at: Union[Unset, datetime.datetime] = UNSET
    token: Union[Unset, str] = UNSET
    whep_url: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        expires_at: Union[Unset, str] = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()

        token = self.token

        whep_url = self.whep_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if expires_at is not UNSET:
            field_dict["expiresAt"] = expires_at
        if token is not UNSET:
            field_dict["token"] = token
        if whep_url is not UNSET:
            field_dict["whepUrl"] = whep_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _expires_at = d.pop("expiresAt", UNSET)
        expires_at: Union[Unset, datetime.datetime]
        if isinstance(_expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = isoparse(_expires_at)

        token = d.pop("token", UNSET)

        whep_url = d.pop("whepUrl", UNSET)

        start_camera_live_view_response_200 = cls(
            expires_at=expires_at,
            token=token,
            whep_url=whep_url,
        )

        start_camera_live_view_response_200.additional_properties = d
        return start_camera_live_view_response_200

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
