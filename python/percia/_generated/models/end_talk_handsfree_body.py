from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.end_talk_handsfree_body_outcome import EndTalkHandsfreeBodyOutcome

T = TypeVar("T", bound="EndTalkHandsfreeBody")


@_attrs_define
class EndTalkHandsfreeBody:
    """
    Attributes:
        barge_ins (int): Times the person spoke over a reply.
        muted_seconds (float):
        outcome (EndTalkHandsfreeBodyOutcome):
        session_id (UUID): From POST /talk/handsfree/start.
        turns (int): Things the person said that were sent to the chat.
    """

    barge_ins: int
    muted_seconds: float
    outcome: EndTalkHandsfreeBodyOutcome
    session_id: UUID
    turns: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        barge_ins = self.barge_ins

        muted_seconds = self.muted_seconds

        outcome = self.outcome.value

        session_id = str(self.session_id)

        turns = self.turns

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "bargeIns": barge_ins,
                "mutedSeconds": muted_seconds,
                "outcome": outcome,
                "sessionId": session_id,
                "turns": turns,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        barge_ins = d.pop("bargeIns")

        muted_seconds = d.pop("mutedSeconds")

        outcome = EndTalkHandsfreeBodyOutcome(d.pop("outcome"))

        session_id = UUID(d.pop("sessionId"))

        turns = d.pop("turns")

        end_talk_handsfree_body = cls(
            barge_ins=barge_ins,
            muted_seconds=muted_seconds,
            outcome=outcome,
            session_id=session_id,
            turns=turns,
        )

        end_talk_handsfree_body.additional_properties = d
        return end_talk_handsfree_body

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
