from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.spoken_text_by_character import SpokenTextByCharacter
from ...types import Response


def _get_kwargs(
    corpusname: str,
    playname: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/corpora/{corpusname}/plays/{playname}/spoken-text-by-character".format(
            corpusname=quote(str(corpusname), safe=""),
            playname=quote(str(playname), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | list[SpokenTextByCharacter] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = SpokenTextByCharacter.from_dict(response_200_item_data)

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
) -> Response[Any | list[SpokenTextByCharacter]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    corpusname: str,
    playname: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | list[SpokenTextByCharacter]]:
    """Get spoken text for each character of a play

    Args:
        corpusname (str):
        playname (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[SpokenTextByCharacter]]
    """

    kwargs = _get_kwargs(
        corpusname=corpusname,
        playname=playname,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    corpusname: str,
    playname: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | list[SpokenTextByCharacter] | None:
    """Get spoken text for each character of a play

    Args:
        corpusname (str):
        playname (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[SpokenTextByCharacter]
    """

    return sync_detailed(
        corpusname=corpusname,
        playname=playname,
        client=client,
    ).parsed


async def asyncio_detailed(
    corpusname: str,
    playname: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | list[SpokenTextByCharacter]]:
    """Get spoken text for each character of a play

    Args:
        corpusname (str):
        playname (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[SpokenTextByCharacter]]
    """

    kwargs = _get_kwargs(
        corpusname=corpusname,
        playname=playname,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    corpusname: str,
    playname: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | list[SpokenTextByCharacter] | None:
    """Get spoken text for each character of a play

    Args:
        corpusname (str):
        playname (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[SpokenTextByCharacter]
    """

    return (
        await asyncio_detailed(
            corpusname=corpusname,
            playname=playname,
            client=client,
        )
    ).parsed
