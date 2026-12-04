from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    TypeVar,
    Union,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_site_zones_response_200_zones_item import (
        GetSiteZonesResponse200ZonesItem,
    )


T = TypeVar("T", bound="GetSiteZonesResponse200")


@_attrs_define
class GetSiteZonesResponse200:
    """
    Attributes:
        site_id (str):
        zones (list['GetSiteZonesResponse200ZonesItem']):
        revision (Union[None, Unset, int]):
    """

    site_id: str
    zones: list["GetSiteZonesResponse200ZonesItem"]
    revision: Union[None, Unset, int] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        site_id = self.site_id

        zones = []
        for zones_item_data in self.zones:
            zones_item = zones_item_data.to_dict()
            zones.append(zones_item)

        revision: Union[None, Unset, int]
        if isinstance(self.revision, Unset):
            revision = UNSET
        else:
            revision = self.revision

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "siteId": site_id,
                "zones": zones,
            }
        )
        if revision is not UNSET:
            field_dict["revision"] = revision

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_site_zones_response_200_zones_item import (
            GetSiteZonesResponse200ZonesItem,
        )

        d = dict(src_dict)
        site_id = d.pop("siteId")

        zones = []
        _zones = d.pop("zones")
        for zones_item_data in _zones:
            zones_item = GetSiteZonesResponse200ZonesItem.from_dict(zones_item_data)

            zones.append(zones_item)

        def _parse_revision(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        revision = _parse_revision(d.pop("revision", UNSET))

        get_site_zones_response_200 = cls(
            site_id=site_id,
            zones=zones,
            revision=revision,
        )

        get_site_zones_response_200.additional_properties = d
        return get_site_zones_response_200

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
