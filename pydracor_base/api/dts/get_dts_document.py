from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_dts_document_media_type import GetDtsDocumentMediaType
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    resource: str,
    ref: str | Unset = UNSET,
    start: str | Unset = UNSET,
    end: str | Unset = UNSET,
    tree: str | Unset = UNSET,
    media_type: GetDtsDocumentMediaType
    | Unset = GetDtsDocumentMediaType.APPLICATIONTEIXML,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["resource"] = resource

    params["ref"] = ref

    params["start"] = start

    params["end"] = end

    params["tree"] = tree

    json_media_type: str | Unset = UNSET
    if not isinstance(media_type, Unset):
        json_media_type = media_type.value

    params["mediaType"] = json_media_type

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/dts/document",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | str | None:
    if response.status_code == 200:
        response_200 = response.text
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
) -> Response[Any | str]:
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
    tree: str | Unset = UNSET,
    media_type: GetDtsDocumentMediaType
    | Unset = GetDtsDocumentMediaType.APPLICATIONTEIXML,
) -> Response[Any | str]:
    """DTS document endpoint

     Returns the TEI of a play, or a CitableUnit or range of CitableUnits embedded in `<dts:wrapper>`
    after the `teiHeader`. With `mediaType=text/plain` the plain text of the play or fragment is
    returned instead. TEI is sent as `application/tei+xml`, or as `application/xml` if the `Accept`
    header prefers it, as those of web browsers do. See the [specification of the document
    endpoint](https://dtsapi.org/specifications/versions/v1.0/#document-endpoint).

    Args:
        resource (str):
        ref (str | Unset):
        start (str | Unset):
        end (str | Unset):
        tree (str | Unset):
        media_type (GetDtsDocumentMediaType | Unset):  Default:
            GetDtsDocumentMediaType.APPLICATIONTEIXML.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | str]
    """

    kwargs = _get_kwargs(
        resource=resource,
        ref=ref,
        start=start,
        end=end,
        tree=tree,
        media_type=media_type,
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
    tree: str | Unset = UNSET,
    media_type: GetDtsDocumentMediaType
    | Unset = GetDtsDocumentMediaType.APPLICATIONTEIXML,
) -> Any | str | None:
    """DTS document endpoint

     Returns the TEI of a play, or a CitableUnit or range of CitableUnits embedded in `<dts:wrapper>`
    after the `teiHeader`. With `mediaType=text/plain` the plain text of the play or fragment is
    returned instead. TEI is sent as `application/tei+xml`, or as `application/xml` if the `Accept`
    header prefers it, as those of web browsers do. See the [specification of the document
    endpoint](https://dtsapi.org/specifications/versions/v1.0/#document-endpoint).

    Args:
        resource (str):
        ref (str | Unset):
        start (str | Unset):
        end (str | Unset):
        tree (str | Unset):
        media_type (GetDtsDocumentMediaType | Unset):  Default:
            GetDtsDocumentMediaType.APPLICATIONTEIXML.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | str
    """

    return sync_detailed(
        client=client,
        resource=resource,
        ref=ref,
        start=start,
        end=end,
        tree=tree,
        media_type=media_type,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    resource: str,
    ref: str | Unset = UNSET,
    start: str | Unset = UNSET,
    end: str | Unset = UNSET,
    tree: str | Unset = UNSET,
    media_type: GetDtsDocumentMediaType
    | Unset = GetDtsDocumentMediaType.APPLICATIONTEIXML,
) -> Response[Any | str]:
    """DTS document endpoint

     Returns the TEI of a play, or a CitableUnit or range of CitableUnits embedded in `<dts:wrapper>`
    after the `teiHeader`. With `mediaType=text/plain` the plain text of the play or fragment is
    returned instead. TEI is sent as `application/tei+xml`, or as `application/xml` if the `Accept`
    header prefers it, as those of web browsers do. See the [specification of the document
    endpoint](https://dtsapi.org/specifications/versions/v1.0/#document-endpoint).

    Args:
        resource (str):
        ref (str | Unset):
        start (str | Unset):
        end (str | Unset):
        tree (str | Unset):
        media_type (GetDtsDocumentMediaType | Unset):  Default:
            GetDtsDocumentMediaType.APPLICATIONTEIXML.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | str]
    """

    kwargs = _get_kwargs(
        resource=resource,
        ref=ref,
        start=start,
        end=end,
        tree=tree,
        media_type=media_type,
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
    tree: str | Unset = UNSET,
    media_type: GetDtsDocumentMediaType
    | Unset = GetDtsDocumentMediaType.APPLICATIONTEIXML,
) -> Any | str | None:
    """DTS document endpoint

     Returns the TEI of a play, or a CitableUnit or range of CitableUnits embedded in `<dts:wrapper>`
    after the `teiHeader`. With `mediaType=text/plain` the plain text of the play or fragment is
    returned instead. TEI is sent as `application/tei+xml`, or as `application/xml` if the `Accept`
    header prefers it, as those of web browsers do. See the [specification of the document
    endpoint](https://dtsapi.org/specifications/versions/v1.0/#document-endpoint).

    Args:
        resource (str):
        ref (str | Unset):
        start (str | Unset):
        end (str | Unset):
        tree (str | Unset):
        media_type (GetDtsDocumentMediaType | Unset):  Default:
            GetDtsDocumentMediaType.APPLICATIONTEIXML.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | str
    """

    return (
        await asyncio_detailed(
            client=client,
            resource=resource,
            ref=ref,
            start=start,
            end=end,
            tree=tree,
            media_type=media_type,
        )
    ).parsed
