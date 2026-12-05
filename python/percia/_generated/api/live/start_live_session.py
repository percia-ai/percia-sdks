from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.start_live_session_body import StartLiveSessionBody
from ...models.start_live_session_response_201 import StartLiveSessionResponse201
from ...types import Response


def _get_kwargs(
    *,
    body: StartLiveSessionBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/live/sessions",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[Union[Error, StartLiveSessionResponse201]]:
    if response.status_code == 201:
        response_201 = StartLiveSessionResponse201.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 402:
        response_402 = Error.from_dict(response.json())

        return response_402

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[Union[Error, StartLiveSessionResponse201]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: StartLiveSessionBody,
) -> Response[Union[Error, StartLiveSessionResponse201]]:
    r"""Start a Live (Beta) session on one of your cameras: ask it questions and get alerts. Caps for every
    account: a session lasts at most 600 s and USD 10 (the engine currently ends a session at USD 5.00,
    so read `endedReason` and `spendUsd`), ends after 120 s without a question or poll, USD 50 a day per
    account; 5 open sessions per account, 20 open in all. Free during the Beta: `billedMinutes` is 0.
    Cameras only in this version (paired, push or link cameras that are online); the browser-frames
    source (\"this device's camera\") stays in the app. `alertWhen` is the alert condition (\"tell me
    when ...\"). The session starts in the background: an ask in the first 90 seconds can answer 503
    `live_starting`. Stop it with POST /live/sessions/{id}/stop.

    Args:
        body (StartLiveSessionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Error, StartLiveSessionResponse201]]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: StartLiveSessionBody,
) -> Optional[Union[Error, StartLiveSessionResponse201]]:
    r"""Start a Live (Beta) session on one of your cameras: ask it questions and get alerts. Caps for every
    account: a session lasts at most 600 s and USD 10 (the engine currently ends a session at USD 5.00,
    so read `endedReason` and `spendUsd`), ends after 120 s without a question or poll, USD 50 a day per
    account; 5 open sessions per account, 20 open in all. Free during the Beta: `billedMinutes` is 0.
    Cameras only in this version (paired, push or link cameras that are online); the browser-frames
    source (\"this device's camera\") stays in the app. `alertWhen` is the alert condition (\"tell me
    when ...\"). The session starts in the background: an ask in the first 90 seconds can answer 503
    `live_starting`. Stop it with POST /live/sessions/{id}/stop.

    Args:
        body (StartLiveSessionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Error, StartLiveSessionResponse201]
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: StartLiveSessionBody,
) -> Response[Union[Error, StartLiveSessionResponse201]]:
    r"""Start a Live (Beta) session on one of your cameras: ask it questions and get alerts. Caps for every
    account: a session lasts at most 600 s and USD 10 (the engine currently ends a session at USD 5.00,
    so read `endedReason` and `spendUsd`), ends after 120 s without a question or poll, USD 50 a day per
    account; 5 open sessions per account, 20 open in all. Free during the Beta: `billedMinutes` is 0.
    Cameras only in this version (paired, push or link cameras that are online); the browser-frames
    source (\"this device's camera\") stays in the app. `alertWhen` is the alert condition (\"tell me
    when ...\"). The session starts in the background: an ask in the first 90 seconds can answer 503
    `live_starting`. Stop it with POST /live/sessions/{id}/stop.

    Args:
        body (StartLiveSessionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Error, StartLiveSessionResponse201]]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: StartLiveSessionBody,
) -> Optional[Union[Error, StartLiveSessionResponse201]]:
    r"""Start a Live (Beta) session on one of your cameras: ask it questions and get alerts. Caps for every
    account: a session lasts at most 600 s and USD 10 (the engine currently ends a session at USD 5.00,
    so read `endedReason` and `spendUsd`), ends after 120 s without a question or poll, USD 50 a day per
    account; 5 open sessions per account, 20 open in all. Free during the Beta: `billedMinutes` is 0.
    Cameras only in this version (paired, push or link cameras that are online); the browser-frames
    source (\"this device's camera\") stays in the app. `alertWhen` is the alert condition (\"tell me
    when ...\"). The session starts in the background: an ask in the first 90 seconds can answer 503
    `live_starting`. Stop it with POST /live/sessions/{id}/stop.

    Args:
        body (StartLiveSessionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Error, StartLiveSessionResponse201]
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
