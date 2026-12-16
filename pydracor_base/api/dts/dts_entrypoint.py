from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.dts_entrypoint import DtsEntrypoint
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/dts",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DtsEntrypoint | None:
    if response.status_code == 200:
        response_200 = DtsEntrypoint.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[DtsEntrypoint]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[DtsEntrypoint]:
    """DTS entry endpoint

     Entry endpoint of the [Distributed Text Services
    (DTS)](https://dtsapi.org/specifications/versions/v1.0/) API, version 1.0. Returns the URI templates
    of the collection, navigation and document endpoints.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DtsEntrypoint]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> DtsEntrypoint | None:
    """DTS entry endpoint

     Entry endpoint of the [Distributed Text Services
    (DTS)](https://dtsapi.org/specifications/versions/v1.0/) API, version 1.0. Returns the URI templates
    of the collection, navigation and document endpoints.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DtsEntrypoint
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[DtsEntrypoint]:
    """DTS entry endpoint

     Entry endpoint of the [Distributed Text Services
    (DTS)](https://dtsapi.org/specifications/versions/v1.0/) API, version 1.0. Returns the URI templates
    of the collection, navigation and document endpoints.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DtsEntrypoint]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> DtsEntrypoint | None:
    """DTS entry endpoint

     Entry endpoint of the [Distributed Text Services
    (DTS)](https://dtsapi.org/specifications/versions/v1.0/) API, version 1.0. Returns the URI templates
    of the collection, navigation and document endpoints.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DtsEntrypoint
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
