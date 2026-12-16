from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.dts_collection import DtsCollection
from ...models.get_dts_collection_nav import GetDtsCollectionNav
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    id: str | Unset = UNSET,
    nav: GetDtsCollectionNav | Unset = UNSET,
    page: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["id"] = id

    json_nav: str | Unset = UNSET
    if not isinstance(nav, Unset):
        json_nav = nav.value

    params["nav"] = json_nav

    params["page"] = page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/dts/collection",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | DtsCollection | None:
    if response.status_code == 200:
        response_200 = DtsCollection.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | DtsCollection]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    id: str | Unset = UNSET,
    nav: GetDtsCollectionNav | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[Any | DtsCollection]:
    """DTS collection endpoint

     Returns the root collection, a corpus or a play (`Resource`) with its members: the corpora of the
    root collection or the plays of a corpus. With `nav=parents` the members are the parent collections
    instead. See the [specification of the collection
    endpoint](https://dtsapi.org/specifications/versions/v1.0/#collection-endpoint).

    Args:
        id (str | Unset):
        nav (GetDtsCollectionNav | Unset):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DtsCollection]
    """

    kwargs = _get_kwargs(
        id=id,
        nav=nav,
        page=page,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    id: str | Unset = UNSET,
    nav: GetDtsCollectionNav | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Any | DtsCollection | None:
    """DTS collection endpoint

     Returns the root collection, a corpus or a play (`Resource`) with its members: the corpora of the
    root collection or the plays of a corpus. With `nav=parents` the members are the parent collections
    instead. See the [specification of the collection
    endpoint](https://dtsapi.org/specifications/versions/v1.0/#collection-endpoint).

    Args:
        id (str | Unset):
        nav (GetDtsCollectionNav | Unset):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DtsCollection
    """

    return sync_detailed(
        client=client,
        id=id,
        nav=nav,
        page=page,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    id: str | Unset = UNSET,
    nav: GetDtsCollectionNav | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[Any | DtsCollection]:
    """DTS collection endpoint

     Returns the root collection, a corpus or a play (`Resource`) with its members: the corpora of the
    root collection or the plays of a corpus. With `nav=parents` the members are the parent collections
    instead. See the [specification of the collection
    endpoint](https://dtsapi.org/specifications/versions/v1.0/#collection-endpoint).

    Args:
        id (str | Unset):
        nav (GetDtsCollectionNav | Unset):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DtsCollection]
    """

    kwargs = _get_kwargs(
        id=id,
        nav=nav,
        page=page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    id: str | Unset = UNSET,
    nav: GetDtsCollectionNav | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Any | DtsCollection | None:
    """DTS collection endpoint

     Returns the root collection, a corpus or a play (`Resource`) with its members: the corpora of the
    root collection or the plays of a corpus. With `nav=parents` the members are the parent collections
    instead. See the [specification of the collection
    endpoint](https://dtsapi.org/specifications/versions/v1.0/#collection-endpoint).

    Args:
        id (str | Unset):
        nav (GetDtsCollectionNav | Unset):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DtsCollection
    """

    return (
        await asyncio_detailed(
            client=client,
            id=id,
            nav=nav,
            page=page,
        )
    ).parsed
