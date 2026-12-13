from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.wikidata_character_with_plays import WikidataCharacterWithPlays
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/characters",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> list[WikidataCharacterWithPlays] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = WikidataCharacterWithPlays.from_dict(
                response_200_item_data
            )

            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[list[WikidataCharacterWithPlays]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[list[WikidataCharacterWithPlays]]:
    """[Experimental] List all characters with a Wikidata ID across all corpora

     **⚠ Experimental — response shape and semantics may change in future
    releases. Do not rely on this endpoint for stable integrations.**

    Returns all characters that have an assigned Wikidata ID, grouped by
    QID and sorted by the number of plays they appear in (descending).
    Wikidata IDs are read from `<idno type="wikidata">` on `person` and
    `personGrp` elements.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[WikidataCharacterWithPlays]]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> list[WikidataCharacterWithPlays] | None:
    """[Experimental] List all characters with a Wikidata ID across all corpora

     **⚠ Experimental — response shape and semantics may change in future
    releases. Do not rely on this endpoint for stable integrations.**

    Returns all characters that have an assigned Wikidata ID, grouped by
    QID and sorted by the number of plays they appear in (descending).
    Wikidata IDs are read from `<idno type="wikidata">` on `person` and
    `personGrp` elements.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[WikidataCharacterWithPlays]
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[list[WikidataCharacterWithPlays]]:
    """[Experimental] List all characters with a Wikidata ID across all corpora

     **⚠ Experimental — response shape and semantics may change in future
    releases. Do not rely on this endpoint for stable integrations.**

    Returns all characters that have an assigned Wikidata ID, grouped by
    QID and sorted by the number of plays they appear in (descending).
    Wikidata IDs are read from `<idno type="wikidata">` on `person` and
    `personGrp` elements.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[WikidataCharacterWithPlays]]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> list[WikidataCharacterWithPlays] | None:
    """[Experimental] List all characters with a Wikidata ID across all corpora

     **⚠ Experimental — response shape and semantics may change in future
    releases. Do not rely on this endpoint for stable integrations.**

    Returns all characters that have an assigned Wikidata ID, grouped by
    QID and sorted by the number of plays they appear in (descending).
    Wikidata IDs are read from `<idno type="wikidata">` on `person` and
    `personGrp` elements.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[WikidataCharacterWithPlays]
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
