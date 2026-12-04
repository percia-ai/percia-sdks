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

T = TypeVar("T", bound="GetConfigResponse200")


@_attrs_define
class GetConfigResponse200:
    """
    Attributes:
        app_url (Union[Unset, str]): This environment's app address, no trailing slash.
        camera_drawer_enabled (Union[Unset, bool]): Present and true only where the app keeps this browser's camera on
            while the person moves between pages (the camera drawer).
        file_sources_enabled (Union[Unset, bool]): Present and true only where video files can be uploaded as a watch
            source.
        integrations_enabled (Union[Unset, bool]): False while integrations are switched off (their routes then answer
            404).
        mail_enabled (Union[Unset, bool]):
        phone_camera_enabled (Union[Unset, bool]): False while cameras are switched off.
        site_origins (Union[Unset, list[str]]): The website's origins: the ones CORS, the session hint and the camera
            hand-off accept.
        site_url (Union[Unset, str]): This environment's website address, no trailing slash.
        talk_chat_enabled (Union[Unset, bool]): Present and true only where Talk to Percia is a conversation.
        talk_hands_free_enabled (Union[Unset, bool]): Present and true when Talk offers hands-free conversations.
        talk_mic_enabled (Union[Unset, bool]): Present and true only where Talk to Percia has voice input.
        talk_speak_enabled (Union[Unset, bool]): Present and true only where Percia can speak her replies.
        turnstile_site_key (Union[Unset, str]):
    """

    app_url: Union[Unset, str] = UNSET
    camera_drawer_enabled: Union[Unset, bool] = UNSET
    file_sources_enabled: Union[Unset, bool] = UNSET
    integrations_enabled: Union[Unset, bool] = UNSET
    mail_enabled: Union[Unset, bool] = UNSET
    phone_camera_enabled: Union[Unset, bool] = UNSET
    site_origins: Union[Unset, list[str]] = UNSET
    site_url: Union[Unset, str] = UNSET
    talk_chat_enabled: Union[Unset, bool] = UNSET
    talk_hands_free_enabled: Union[Unset, bool] = UNSET
    talk_mic_enabled: Union[Unset, bool] = UNSET
    talk_speak_enabled: Union[Unset, bool] = UNSET
    turnstile_site_key: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app_url = self.app_url

        camera_drawer_enabled = self.camera_drawer_enabled

        file_sources_enabled = self.file_sources_enabled

        integrations_enabled = self.integrations_enabled

        mail_enabled = self.mail_enabled

        phone_camera_enabled = self.phone_camera_enabled

        site_origins: Union[Unset, list[str]] = UNSET
        if not isinstance(self.site_origins, Unset):
            site_origins = self.site_origins

        site_url = self.site_url

        talk_chat_enabled = self.talk_chat_enabled

        talk_hands_free_enabled = self.talk_hands_free_enabled

        talk_mic_enabled = self.talk_mic_enabled

        talk_speak_enabled = self.talk_speak_enabled

        turnstile_site_key = self.turnstile_site_key

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if app_url is not UNSET:
            field_dict["appUrl"] = app_url
        if camera_drawer_enabled is not UNSET:
            field_dict["cameraDrawerEnabled"] = camera_drawer_enabled
        if file_sources_enabled is not UNSET:
            field_dict["fileSourcesEnabled"] = file_sources_enabled
        if integrations_enabled is not UNSET:
            field_dict["integrationsEnabled"] = integrations_enabled
        if mail_enabled is not UNSET:
            field_dict["mailEnabled"] = mail_enabled
        if phone_camera_enabled is not UNSET:
            field_dict["phoneCameraEnabled"] = phone_camera_enabled
        if site_origins is not UNSET:
            field_dict["siteOrigins"] = site_origins
        if site_url is not UNSET:
            field_dict["siteUrl"] = site_url
        if talk_chat_enabled is not UNSET:
            field_dict["talkChatEnabled"] = talk_chat_enabled
        if talk_hands_free_enabled is not UNSET:
            field_dict["talkHandsFreeEnabled"] = talk_hands_free_enabled
        if talk_mic_enabled is not UNSET:
            field_dict["talkMicEnabled"] = talk_mic_enabled
        if talk_speak_enabled is not UNSET:
            field_dict["talkSpeakEnabled"] = talk_speak_enabled
        if turnstile_site_key is not UNSET:
            field_dict["turnstileSiteKey"] = turnstile_site_key

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        app_url = d.pop("appUrl", UNSET)

        camera_drawer_enabled = d.pop("cameraDrawerEnabled", UNSET)

        file_sources_enabled = d.pop("fileSourcesEnabled", UNSET)

        integrations_enabled = d.pop("integrationsEnabled", UNSET)

        mail_enabled = d.pop("mailEnabled", UNSET)

        phone_camera_enabled = d.pop("phoneCameraEnabled", UNSET)

        site_origins = cast(list[str], d.pop("siteOrigins", UNSET))

        site_url = d.pop("siteUrl", UNSET)

        talk_chat_enabled = d.pop("talkChatEnabled", UNSET)

        talk_hands_free_enabled = d.pop("talkHandsFreeEnabled", UNSET)

        talk_mic_enabled = d.pop("talkMicEnabled", UNSET)

        talk_speak_enabled = d.pop("talkSpeakEnabled", UNSET)

        turnstile_site_key = d.pop("turnstileSiteKey", UNSET)

        get_config_response_200 = cls(
            app_url=app_url,
            camera_drawer_enabled=camera_drawer_enabled,
            file_sources_enabled=file_sources_enabled,
            integrations_enabled=integrations_enabled,
            mail_enabled=mail_enabled,
            phone_camera_enabled=phone_camera_enabled,
            site_origins=site_origins,
            site_url=site_url,
            talk_chat_enabled=talk_chat_enabled,
            talk_hands_free_enabled=talk_hands_free_enabled,
            talk_mic_enabled=talk_mic_enabled,
            talk_speak_enabled=talk_speak_enabled,
            turnstile_site_key=turnstile_site_key,
        )

        get_config_response_200.additional_properties = d
        return get_config_response_200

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
