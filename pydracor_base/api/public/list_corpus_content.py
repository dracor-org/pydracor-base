from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.corpus import Corpus
from ...types import Response


def _get_kwargs(
    corpusname: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/corpora/{corpusname}".format(
            corpusname=quote(str(corpusname), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | Corpus | None:
    if response.status_code == 200:
        response_200 = Corpus.from_dict(response.json())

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
) -> Response[Any | Corpus]:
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
) -> Response[Any | Corpus]:
    """List corpus content

     Lists all plays available in the corpus including the id, title, author(s) and other meta data.

    Args:
        corpusname (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Corpus]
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
) -> Any | Corpus | None:
    """List corpus content

     Lists all plays available in the corpus including the id, title, author(s) and other meta data.

    Args:
        corpusname (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Corpus
    """

    return sync_detailed(
        corpusname=corpusname,
        client=client,
    ).parsed


async def asyncio_detailed(
    corpusname: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | Corpus]:
    """List corpus content

     Lists all plays available in the corpus including the id, title, author(s) and other meta data.

    Args:
        corpusname (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Corpus]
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
) -> Any | Corpus | None:
    """List corpus content

     Lists all plays available in the corpus including the id, title, author(s) and other meta data.

    Args:
        corpusname (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Corpus
    """

    return (
        await asyncio_detailed(
            corpusname=corpusname,
            client=client,
        )
    ).parsed
