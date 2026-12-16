from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.play_metadata import PlayMetadata
from ...types import Response


def _get_kwargs(
    corpusname: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/corpora/{corpusname}/metadata".format(
            corpusname=quote(str(corpusname), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | list[PlayMetadata] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = PlayMetadata.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | list[PlayMetadata]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    corpusname: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | list[PlayMetadata]]:
    """List of metadata for all plays in a corpus

    Args:
        corpusname (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[PlayMetadata]]
    """

    kwargs = _get_kwargs(
        corpusname=corpusname,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    corpusname: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | list[PlayMetadata] | None:
    """List of metadata for all plays in a corpus

    Args:
        corpusname (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[PlayMetadata]
    """

    return sync_detailed(
        corpusname=corpusname,
        client=client,
    ).parsed


async def asyncio_detailed(
    corpusname: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | list[PlayMetadata]]:
    """List of metadata for all plays in a corpus

    Args:
        corpusname (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[PlayMetadata]]
    """

    kwargs = _get_kwargs(
        corpusname=corpusname,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    corpusname: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | list[PlayMetadata] | None:
    """List of metadata for all plays in a corpus

    Args:
        corpusname (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[PlayMetadata]
    """

    return (
        await asyncio_detailed(
            corpusname=corpusname,
            client=client,
        )
    ).parsed
