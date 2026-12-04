from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetPlanResponse200MonthToDate")


@_attrs_define
class GetPlanResponse200MonthToDate:
    """
    Attributes:
        billable_minutes (Union[Unset, int]): This month's minutes billed to the card.
        camera_minutes (Union[Unset, int]):
        cents (Union[Unset, int]):
        credit_minutes (Union[Unset, int]): This month's minutes covered by credits.
        free_minutes (Union[Unset, int]): This month's minutes covered by the monthly free minutes and the card bonus.
    """

    billable_minutes: Union[Unset, int] = UNSET
    camera_minutes: Union[Unset, int] = UNSET
    cents: Union[Unset, int] = UNSET
    credit_minutes: Union[Unset, int] = UNSET
    free_minutes: Union[Unset, int] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        billable_minutes = self.billable_minutes

        camera_minutes = self.camera_minutes

        cents = self.cents

        credit_minutes = self.credit_minutes

        free_minutes = self.free_minutes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if billable_minutes is not UNSET:
            field_dict["billableMinutes"] = billable_minutes
        if camera_minutes is not UNSET:
            field_dict["cameraMinutes"] = camera_minutes
        if cents is not UNSET:
            field_dict["cents"] = cents
        if credit_minutes is not UNSET:
            field_dict["creditMinutes"] = credit_minutes
        if free_minutes is not UNSET:
            field_dict["freeMinutes"] = free_minutes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        billable_minutes = d.pop("billableMinutes", UNSET)

        camera_minutes = d.pop("cameraMinutes", UNSET)

        cents = d.pop("cents", UNSET)

        credit_minutes = d.pop("creditMinutes", UNSET)

        free_minutes = d.pop("freeMinutes", UNSET)

        get_plan_response_200_month_to_date = cls(
            billable_minutes=billable_minutes,
            camera_minutes=camera_minutes,
            cents=cents,
            credit_minutes=credit_minutes,
            free_minutes=free_minutes,
        )

        get_plan_response_200_month_to_date.additional_properties = d
        return get_plan_response_200_month_to_date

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
