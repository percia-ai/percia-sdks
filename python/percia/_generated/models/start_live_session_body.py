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
    from ..models.start_live_session_body_source import StartLiveSessionBodySource


T = TypeVar("T", bound="StartLiveSessionBody")


@_attrs_define
class StartLiveSessionBody:
    """
    Attributes:
        source (StartLiveSessionBodySource):
        alert_when (Union[Unset, str]): "Tell me when ...": the alert condition the session watches for while it is
            open.
    """

    source: "StartLiveSessionBodySource"
    alert_when: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source = self.source.to_dict()

        alert_when = self.alert_when

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "source": source,
            }
        )
        if alert_when is not UNSET:
            field_dict["alertWhen"] = alert_when

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.start_live_session_body_source import StartLiveSessionBodySource

        d = dict(src_dict)
        source = StartLiveSessionBodySource.from_dict(d.pop("source"))

        alert_when = d.pop("alertWhen", UNSET)

        start_live_session_body = cls(
            source=source,
            alert_when=alert_when,
        )

        start_live_session_body.additional_properties = d
        return start_live_session_body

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
