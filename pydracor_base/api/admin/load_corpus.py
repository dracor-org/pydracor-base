from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.load_corpus_response_202 import LoadCorpusResponse202
from ...types import Response


def _get_kwargs(
    corpusname: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/corpora/{corpusname}".format(
            corpusname=quote(str(corpusname), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | LoadCorpusResponse202 | None:
    if response.status_code == 202:
        response_202 = LoadCorpusResponse202.from_dict(response.json())

        return response_202

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 409:
        response_409 = cast(Any, None)
        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | LoadCorpusResponse202]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    corpusname: str,
    *,
    client: AuthenticatedClient,
) -> Response[Any | LoadCorpusResponse202]:
    """Load corpus data from its repository

     Posting to the corpus URI reloads the data for this corpus from its repository (if defined). The
    request needs no body. For backward compatibility a body like `{"load": true}`, which earlier
    versions required, is still accepted but ignored.

    Args:
        corpusname (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | LoadCorpusResponse202]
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
    client: AuthenticatedClient,
) -> Any | LoadCorpusResponse202 | None:
    """Load corpus data from its repository

     Posting to the corpus URI reloads the data for this corpus from its repository (if defined). The
    request needs no body. For backward compatibility a body like `{"load": true}`, which earlier
    versions required, is still accepted but ignored.

    Args:
        corpusname (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | LoadCorpusResponse202
    """

    return sync_detailed(
        corpusname=corpusname,
        client=client,
    ).parsed


async def asyncio_detailed(
    corpusname: str,
    *,
    client: AuthenticatedClient,
) -> Response[Any | LoadCorpusResponse202]:
    """Load corpus data from its repository

     Posting to the corpus URI reloads the data for this corpus from its repository (if defined). The
    request needs no body. For backward compatibility a body like `{"load": true}`, which earlier
    versions required, is still accepted but ignored.

    Args:
        corpusname (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | LoadCorpusResponse202]
    """

    kwargs = _get_kwargs(
        corpusname=corpusname,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    corpusname: str,
    *,
    client: AuthenticatedClient,
) -> Any | LoadCorpusResponse202 | None:
    """Load corpus data from its repository

     Posting to the corpus URI reloads the data for this corpus from its repository (if defined). The
    request needs no body. For backward compatibility a body like `{"load": true}`, which earlier
    versions required, is still accepted but ignored.

    Args:
        corpusname (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | LoadCorpusResponse202
    """

    return (
        await asyncio_detailed(
            corpusname=corpusname,
            client=client,
        )
    ).parsed
