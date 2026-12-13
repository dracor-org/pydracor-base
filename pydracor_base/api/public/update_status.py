from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.update_status import UpdateStatus
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/update-status",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> UpdateStatus | None:
    if response.status_code == 200:
        response_200 = UpdateStatus.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[UpdateStatus]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[UpdateStatus]:
    """[Experimental] Update status

     **⚠ Experimental — response shape and semantics may change in future
    releases. Do not rely on this endpoint for stable integrations.**

    Shows when the corpora were last modified, which corpora are being
    loaded and how many jobs updating the derived data are pending. Fields
    for loads and syncs are only present while there are any.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[UpdateStatus]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> UpdateStatus | None:
    """[Experimental] Update status

     **⚠ Experimental — response shape and semantics may change in future
    releases. Do not rely on this endpoint for stable integrations.**

    Shows when the corpora were last modified, which corpora are being
    loaded and how many jobs updating the derived data are pending. Fields
    for loads and syncs are only present while there are any.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        UpdateStatus
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[UpdateStatus]:
    """[Experimental] Update status

     **⚠ Experimental — response shape and semantics may change in future
    releases. Do not rely on this endpoint for stable integrations.**

    Shows when the corpora were last modified, which corpora are being
    loaded and how many jobs updating the derived data are pending. Fields
    for loads and syncs are only present while there are any.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[UpdateStatus]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> UpdateStatus | None:
    """[Experimental] Update status

     **⚠ Experimental — response shape and semantics may change in future
    releases. Do not rely on this endpoint for stable integrations.**

    Shows when the corpora were last modified, which corpora are being
    loaded and how many jobs updating the derived data are pending. Fields
    for loads and syncs are only present while there are any.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        UpdateStatus
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
