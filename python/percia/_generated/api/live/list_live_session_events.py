from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_live_session_events_response_200 import (
    ListLiveSessionEventsResponse200,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: str,
    *,
    after: Union[Unset, int] = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["after"] = after

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/live/sessions/{id}/events".format(
            id=id,
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[Union[Error, ListLiveSessionEventsResponse200]]:
    if response.status_code == 200:
        response_200 = ListLiveSessionEventsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[Union[Error, ListLiveSessionEventsResponse200]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
    after: Union[Unset, int] = UNSET,
) -> Response[Union[Error, ListLiveSessionEventsResponse200]]:
    """What happened in a session after `after` (0 = from the start): answers, alerts with a keyframe and
    clip link, and `live.ended`. Poll every 2 seconds while open; each poll counts as activity for the
    idle timeout. After the end it answers one `live.ended` event.

    Args:
        id (str):
        after (Union[Unset, int]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Error, ListLiveSessionEventsResponse200]]
    """

    kwargs = _get_kwargs(
        id=id,
        after=after,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: str,
    *,
    client: AuthenticatedClient,
    after: Union[Unset, int] = UNSET,
) -> Optional[Union[Error, ListLiveSessionEventsResponse200]]:
    """What happened in a session after `after` (0 = from the start): answers, alerts with a keyframe and
    clip link, and `live.ended`. Poll every 2 seconds while open; each poll counts as activity for the
    idle timeout. After the end it answers one `live.ended` event.

    Args:
        id (str):
        after (Union[Unset, int]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Error, ListLiveSessionEventsResponse200]
    """

    return sync_detailed(
        id=id,
        client=client,
        after=after,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
    after: Union[Unset, int] = UNSET,
) -> Response[Union[Error, ListLiveSessionEventsResponse200]]:
    """What happened in a session after `after` (0 = from the start): answers, alerts with a keyframe and
    clip link, and `live.ended`. Poll every 2 seconds while open; each poll counts as activity for the
    idle timeout. After the end it answers one `live.ended` event.

    Args:
        id (str):
        after (Union[Unset, int]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Error, ListLiveSessionEventsResponse200]]
    """

    kwargs = _get_kwargs(
        id=id,
        after=after,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient,
    after: Union[Unset, int] = UNSET,
) -> Optional[Union[Error, ListLiveSessionEventsResponse200]]:
    """What happened in a session after `after` (0 = from the start): answers, alerts with a keyframe and
    clip link, and `live.ended`. Poll every 2 seconds while open; each poll counts as activity for the
    idle timeout. After the end it answers one `live.ended` event.

    Args:
        id (str):
        after (Union[Unset, int]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Error, ListLiveSessionEventsResponse200]
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            after=after,
        )
    ).parsed
