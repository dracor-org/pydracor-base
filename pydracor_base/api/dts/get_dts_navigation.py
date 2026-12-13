from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.dts_navigation import DtsNavigation
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    resource: str,
    ref: str | Unset = UNSET,
    start: str | Unset = UNSET,
    end: str | Unset = UNSET,
    down: int | Unset = UNSET,
    tree: str | Unset = UNSET,
    page: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["resource"] = resource

    params["ref"] = ref

    params["start"] = start

    params["end"] = end

    params["down"] = down

    params["tree"] = tree

    params["page"] = page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/dts/navigation",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | DtsNavigation | None:
    if response.status_code == 200:
        response_200 = DtsNavigation.from_dict(response.json())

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
) -> Response[Any | DtsNavigation]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    resource: str,
    ref: str | Unset = UNSET,
    start: str | Unset = UNSET,
    end: str | Unset = UNSET,
    down: int | Unset = UNSET,
    tree: str | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[Any | DtsNavigation]:
    """DTS navigation endpoint

     Returns CitableUnits of the citation tree of a play. Level 1 consists of `front`, `body` and `back`,
    followed by nested `div`s (acts, scenes), with speeches (`sp`), stage directions (`stage`), `set`,
    `castList` and `titlePage` as leaves. See the [specification of the navigation
    endpoint](https://dtsapi.org/specifications/versions/v1.0/#navigation-endpoint) for how `ref`,
    `start`, `end` and `down` combine.

    Args:
        resource (str):
        ref (str | Unset):
        start (str | Unset):
        end (str | Unset):
        down (int | Unset):
        tree (str | Unset):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DtsNavigation]
    """

    kwargs = _get_kwargs(
        resource=resource,
        ref=ref,
        start=start,
        end=end,
        down=down,
        tree=tree,
        page=page,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    resource: str,
    ref: str | Unset = UNSET,
    start: str | Unset = UNSET,
    end: str | Unset = UNSET,
    down: int | Unset = UNSET,
    tree: str | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Any | DtsNavigation | None:
    """DTS navigation endpoint

     Returns CitableUnits of the citation tree of a play. Level 1 consists of `front`, `body` and `back`,
    followed by nested `div`s (acts, scenes), with speeches (`sp`), stage directions (`stage`), `set`,
    `castList` and `titlePage` as leaves. See the [specification of the navigation
    endpoint](https://dtsapi.org/specifications/versions/v1.0/#navigation-endpoint) for how `ref`,
    `start`, `end` and `down` combine.

    Args:
        resource (str):
        ref (str | Unset):
        start (str | Unset):
        end (str | Unset):
        down (int | Unset):
        tree (str | Unset):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DtsNavigation
    """

    return sync_detailed(
        client=client,
        resource=resource,
        ref=ref,
        start=start,
        end=end,
        down=down,
        tree=tree,
        page=page,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    resource: str,
    ref: str | Unset = UNSET,
    start: str | Unset = UNSET,
    end: str | Unset = UNSET,
    down: int | Unset = UNSET,
    tree: str | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[Any | DtsNavigation]:
    """DTS navigation endpoint

     Returns CitableUnits of the citation tree of a play. Level 1 consists of `front`, `body` and `back`,
    followed by nested `div`s (acts, scenes), with speeches (`sp`), stage directions (`stage`), `set`,
    `castList` and `titlePage` as leaves. See the [specification of the navigation
    endpoint](https://dtsapi.org/specifications/versions/v1.0/#navigation-endpoint) for how `ref`,
    `start`, `end` and `down` combine.

    Args:
        resource (str):
        ref (str | Unset):
        start (str | Unset):
        end (str | Unset):
        down (int | Unset):
        tree (str | Unset):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DtsNavigation]
    """

    kwargs = _get_kwargs(
        resource=resource,
        ref=ref,
        start=start,
        end=end,
        down=down,
        tree=tree,
        page=page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    resource: str,
    ref: str | Unset = UNSET,
    start: str | Unset = UNSET,
    end: str | Unset = UNSET,
    down: int | Unset = UNSET,
    tree: str | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Any | DtsNavigation | None:
    """DTS navigation endpoint

     Returns CitableUnits of the citation tree of a play. Level 1 consists of `front`, `body` and `back`,
    followed by nested `div`s (acts, scenes), with speeches (`sp`), stage directions (`stage`), `set`,
    `castList` and `titlePage` as leaves. See the [specification of the navigation
    endpoint](https://dtsapi.org/specifications/versions/v1.0/#navigation-endpoint) for how `ref`,
    `start`, `end` and `down` combine.

    Args:
        resource (str):
        ref (str | Unset):
        start (str | Unset):
        end (str | Unset):
        down (int | Unset):
        tree (str | Unset):
        page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DtsNavigation
    """

    return (
        await asyncio_detailed(
            client=client,
            resource=resource,
            ref=ref,
            start=start,
            end=end,
            down=down,
            tree=tree,
            page=page,
        )
    ).parsed
