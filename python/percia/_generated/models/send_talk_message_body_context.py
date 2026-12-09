from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    TypeVar,
    Union,
)
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.send_talk_message_body_context_mode import SendTalkMessageBodyContextMode
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.send_talk_message_body_context_extras import (
        SendTalkMessageBodyContextExtras,
    )
    from ..models.send_talk_message_body_context_things_item import (
        SendTalkMessageBodyContextThingsItem,
    )


T = TypeVar("T", bound="SendTalkMessageBodyContext")


@_attrs_define
class SendTalkMessageBodyContext:
    """What the page already has: the open draft, the chosen camera and the browser's time zone.

    Attributes:
        agent_id (Union[Unset, str]):
        buttons_open (Union[Unset, bool]): A draft's Start watching and Run a test buttons are on screen and untapped.
        camera_id (Union[Unset, str]):
        draft_id (Union[Unset, UUID]):
        engine (Union[Unset, str]): The engine a tester chose for the open draft (checked on the server).
        extras (Union[Unset, SendTalkMessageBodyContextExtras]):
        link (Union[Unset, str]):
        mode (Union[Unset, SendTalkMessageBodyContextMode]): A tester's replies are spoken: keep them short.
        source_url (Union[Unset, str]): The video link or uploaded file chosen on screen, kept by the page until another
            source is chosen.
        start_asked (Union[Unset, bool]): The person's own message asked to start, and the page starts a ready watch by
            itself after a countdown they can cancel (B58).
        things (Union[Unset, list['SendTalkMessageBodyContextThingsItem']]):
        things_name (Union[Unset, str]):
        time_zone (Union[Unset, str]):
        wide (Union[Unset, bool]): The "Your watch" panel is beside the chat, so a draft's buttons are there.
    """

    agent_id: Union[Unset, str] = UNSET
    buttons_open: Union[Unset, bool] = UNSET
    camera_id: Union[Unset, str] = UNSET
    draft_id: Union[Unset, UUID] = UNSET
    engine: Union[Unset, str] = UNSET
    extras: Union[Unset, "SendTalkMessageBodyContextExtras"] = UNSET
    link: Union[Unset, str] = UNSET
    mode: Union[Unset, SendTalkMessageBodyContextMode] = UNSET
    source_url: Union[Unset, str] = UNSET
    start_asked: Union[Unset, bool] = UNSET
    things: Union[Unset, list["SendTalkMessageBodyContextThingsItem"]] = UNSET
    things_name: Union[Unset, str] = UNSET
    time_zone: Union[Unset, str] = UNSET
    wide: Union[Unset, bool] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        agent_id = self.agent_id

        buttons_open = self.buttons_open

        camera_id = self.camera_id

        draft_id: Union[Unset, str] = UNSET
        if not isinstance(self.draft_id, Unset):
            draft_id = str(self.draft_id)

        engine = self.engine

        extras: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.extras, Unset):
            extras = self.extras.to_dict()

        link = self.link

        mode: Union[Unset, str] = UNSET
        if not isinstance(self.mode, Unset):
            mode = self.mode.value

        source_url = self.source_url

        start_asked = self.start_asked

        things: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.things, Unset):
            things = []
            for things_item_data in self.things:
                things_item = things_item_data.to_dict()
                things.append(things_item)

        things_name = self.things_name

        time_zone = self.time_zone

        wide = self.wide

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if agent_id is not UNSET:
            field_dict["agentId"] = agent_id
        if buttons_open is not UNSET:
            field_dict["buttonsOpen"] = buttons_open
        if camera_id is not UNSET:
            field_dict["cameraId"] = camera_id
        if draft_id is not UNSET:
            field_dict["draftId"] = draft_id
        if engine is not UNSET:
            field_dict["engine"] = engine
        if extras is not UNSET:
            field_dict["extras"] = extras
        if link is not UNSET:
            field_dict["link"] = link
        if mode is not UNSET:
            field_dict["mode"] = mode
        if source_url is not UNSET:
            field_dict["sourceUrl"] = source_url
        if start_asked is not UNSET:
            field_dict["startAsked"] = start_asked
        if things is not UNSET:
            field_dict["things"] = things
        if things_name is not UNSET:
            field_dict["thingsName"] = things_name
        if time_zone is not UNSET:
            field_dict["timeZone"] = time_zone
        if wide is not UNSET:
            field_dict["wide"] = wide

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.send_talk_message_body_context_extras import (
            SendTalkMessageBodyContextExtras,
        )
        from ..models.send_talk_message_body_context_things_item import (
            SendTalkMessageBodyContextThingsItem,
        )

        d = dict(src_dict)
        agent_id = d.pop("agentId", UNSET)

        buttons_open = d.pop("buttonsOpen", UNSET)

        camera_id = d.pop("cameraId", UNSET)

        _draft_id = d.pop("draftId", UNSET)
        draft_id: Union[Unset, UUID]
        if isinstance(_draft_id, Unset):
            draft_id = UNSET
        else:
            draft_id = UUID(_draft_id)

        engine = d.pop("engine", UNSET)

        _extras = d.pop("extras", UNSET)
        extras: Union[Unset, SendTalkMessageBodyContextExtras]
        if isinstance(_extras, Unset):
            extras = UNSET
        else:
            extras = SendTalkMessageBodyContextExtras.from_dict(_extras)

        link = d.pop("link", UNSET)

        _mode = d.pop("mode", UNSET)
        mode: Union[Unset, SendTalkMessageBodyContextMode]
        if isinstance(_mode, Unset):
            mode = UNSET
        else:
            mode = SendTalkMessageBodyContextMode(_mode)

        source_url = d.pop("sourceUrl", UNSET)

        start_asked = d.pop("startAsked", UNSET)

        things = []
        _things = d.pop("things", UNSET)
        for things_item_data in _things or []:
            things_item = SendTalkMessageBodyContextThingsItem.from_dict(things_item_data)

            things.append(things_item)

        things_name = d.pop("thingsName", UNSET)

        time_zone = d.pop("timeZone", UNSET)

        wide = d.pop("wide", UNSET)

        send_talk_message_body_context = cls(
            agent_id=agent_id,
            buttons_open=buttons_open,
            camera_id=camera_id,
            draft_id=draft_id,
            engine=engine,
            extras=extras,
            link=link,
            mode=mode,
            source_url=source_url,
            start_asked=start_asked,
            things=things,
            things_name=things_name,
            time_zone=time_zone,
            wide=wide,
        )

        send_talk_message_body_context.additional_properties = d
        return send_talk_message_body_context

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
