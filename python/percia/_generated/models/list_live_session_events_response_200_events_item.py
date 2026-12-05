import datetime
from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.list_live_session_events_response_200_events_item_type import (
    ListLiveSessionEventsResponse200EventsItemType,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ListLiveSessionEventsResponse200EventsItem")


@_attrs_define
class ListLiveSessionEventsResponse200EventsItem:
    """
    Attributes:
        at (Union[Unset, datetime.datetime]):
        clip_url (Union[None, Unset, str]): A signed link to the 4 second alert clip (MP4, byte ranges), valid ten
            minutes.
        condition_id (Union[Unset, str]):
        keyframe_url (Union[None, Unset, str]): A signed link to the picture (JPEG), valid ten minutes; no credential
            needed.
        seq (Union[Unset, int]): Pass the last one you saw as `after`.
        text (Union[Unset, str]): The answer, the alert text or the reason the session ended.
        type_ (Union[Unset, ListLiveSessionEventsResponse200EventsItemType]):
    """

    at: Union[Unset, datetime.datetime] = UNSET
    clip_url: Union[None, Unset, str] = UNSET
    condition_id: Union[Unset, str] = UNSET
    keyframe_url: Union[None, Unset, str] = UNSET
    seq: Union[Unset, int] = UNSET
    text: Union[Unset, str] = UNSET
    type_: Union[Unset, ListLiveSessionEventsResponse200EventsItemType] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        at: Union[Unset, str] = UNSET
        if not isinstance(self.at, Unset):
            at = self.at.isoformat()

        clip_url: Union[None, Unset, str]
        if isinstance(self.clip_url, Unset):
            clip_url = UNSET
        else:
            clip_url = self.clip_url

        condition_id = self.condition_id

        keyframe_url: Union[None, Unset, str]
        if isinstance(self.keyframe_url, Unset):
            keyframe_url = UNSET
        else:
            keyframe_url = self.keyframe_url

        seq = self.seq

        text = self.text

        type_: Union[Unset, str] = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if at is not UNSET:
            field_dict["at"] = at
        if clip_url is not UNSET:
            field_dict["clipUrl"] = clip_url
        if condition_id is not UNSET:
            field_dict["conditionId"] = condition_id
        if keyframe_url is not UNSET:
            field_dict["keyframeUrl"] = keyframe_url
        if seq is not UNSET:
            field_dict["seq"] = seq
        if text is not UNSET:
            field_dict["text"] = text
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _at = d.pop("at", UNSET)
        at: Union[Unset, datetime.datetime]
        if isinstance(_at, Unset):
            at = UNSET
        else:
            at = isoparse(_at)

        def _parse_clip_url(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        clip_url = _parse_clip_url(d.pop("clipUrl", UNSET))

        condition_id = d.pop("conditionId", UNSET)

        def _parse_keyframe_url(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        keyframe_url = _parse_keyframe_url(d.pop("keyframeUrl", UNSET))

        seq = d.pop("seq", UNSET)

        text = d.pop("text", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: Union[Unset, ListLiveSessionEventsResponse200EventsItemType]
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = ListLiveSessionEventsResponse200EventsItemType(_type_)

        list_live_session_events_response_200_events_item = cls(
            at=at,
            clip_url=clip_url,
            condition_id=condition_id,
            keyframe_url=keyframe_url,
            seq=seq,
            text=text,
            type_=type_,
        )

        list_live_session_events_response_200_events_item.additional_properties = d
        return list_live_session_events_response_200_events_item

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
