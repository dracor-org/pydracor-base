from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.info import Info
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Info | None:
    if response.status_code == 200:
        response_200 = Info.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Info]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Info]:
    """API info

     Shows version numbers of the dracor-api app, the underlying eXist-db and the configured metrics
    service. The metrics service is what new calculations of network metrics will use; the version that
    calculated the metrics of a play is part of `/corpora/{corpusname}/plays/{playname}/metrics`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Info]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> Info | None:
    """API info

     Shows version numbers of the dracor-api app, the underlying eXist-db and the configured metrics
    service. The metrics service is what new calculations of network metrics will use; the version that
    calculated the metrics of a play is part of `/corpora/{corpusname}/plays/{playname}/metrics`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Info
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Info]:
    """API info

     Shows version numbers of the dracor-api app, the underlying eXist-db and the configured metrics
    service. The metrics service is what new calculations of network metrics will use; the version that
    calculated the metrics of a play is part of `/corpora/{corpusname}/plays/{playname}/metrics`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Info]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> Info | None:
    """API info

     Shows version numbers of the dracor-api app, the underlying eXist-db and the configured metrics
    service. The metrics service is what new calculations of network metrics will use; the version that
    calculated the metrics of a play is part of `/corpora/{corpusname}/plays/{playname}/metrics`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Info
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
