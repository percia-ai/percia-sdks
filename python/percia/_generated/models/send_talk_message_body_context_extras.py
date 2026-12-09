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
    from ..models.send_talk_message_body_context_extras_count import (
        SendTalkMessageBodyContextExtrasCount,
    )
    from ..models.send_talk_message_body_context_extras_delivery import (
        SendTalkMessageBodyContextExtrasDelivery,
    )
    from ..models.send_talk_message_body_context_extras_site import (
        SendTalkMessageBodyContextExtrasSite,
    )


T = TypeVar("T", bound="SendTalkMessageBodyContextExtras")


@_attrs_define
class SendTalkMessageBodyContextExtras:
    """
    Attributes:
        count (Union[Unset, SendTalkMessageBodyContextExtrasCount]):
        delivery (Union[Unset, SendTalkMessageBodyContextExtrasDelivery]):
        name (Union[Unset, str]):
        site (Union[Unset, SendTalkMessageBodyContextExtrasSite]):
    """

    count: Union[Unset, "SendTalkMessageBodyContextExtrasCount"] = UNSET
    delivery: Union[Unset, "SendTalkMessageBodyContextExtrasDelivery"] = UNSET
    name: Union[Unset, str] = UNSET
    site: Union[Unset, "SendTalkMessageBodyContextExtrasSite"] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        count: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.count, Unset):
            count = self.count.to_dict()

        delivery: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.delivery, Unset):
            delivery = self.delivery.to_dict()

        name = self.name

        site: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.site, Unset):
            site = self.site.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if count is not UNSET:
            field_dict["count"] = count
        if delivery is not UNSET:
            field_dict["delivery"] = delivery
        if name is not UNSET:
            field_dict["name"] = name
        if site is not UNSET:
            field_dict["site"] = site

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.send_talk_message_body_context_extras_count import (
            SendTalkMessageBodyContextExtrasCount,
        )
        from ..models.send_talk_message_body_context_extras_delivery import (
            SendTalkMessageBodyContextExtrasDelivery,
        )
        from ..models.send_talk_message_body_context_extras_site import (
            SendTalkMessageBodyContextExtrasSite,
        )

        d = dict(src_dict)
        _count = d.pop("count", UNSET)
        count: Union[Unset, SendTalkMessageBodyContextExtrasCount]
        if isinstance(_count, Unset):
            count = UNSET
        else:
            count = SendTalkMessageBodyContextExtrasCount.from_dict(_count)

        _delivery = d.pop("delivery", UNSET)
        delivery: Union[Unset, SendTalkMessageBodyContextExtrasDelivery]
        if isinstance(_delivery, Unset):
            delivery = UNSET
        else:
            delivery = SendTalkMessageBodyContextExtrasDelivery.from_dict(_delivery)

        name = d.pop("name", UNSET)

        _site = d.pop("site", UNSET)
        site: Union[Unset, SendTalkMessageBodyContextExtrasSite]
        if isinstance(_site, Unset):
            site = UNSET
        else:
            site = SendTalkMessageBodyContextExtrasSite.from_dict(_site)

        send_talk_message_body_context_extras = cls(
            count=count,
            delivery=delivery,
            name=name,
            site=site,
        )

        send_talk_message_body_context_extras.additional_properties = d
        return send_talk_message_body_context_extras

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
