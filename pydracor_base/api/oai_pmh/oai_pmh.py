from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.oai_pmh_metadata_prefix import OaiPmhMetadataPrefix
from ...models.oai_pmh_verb import OaiPmhVerb
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    verb: OaiPmhVerb,
    identifier: str | Unset = UNSET,
    metadata_prefix: OaiPmhMetadataPrefix | Unset = UNSET,
    from_: str | Unset = UNSET,
    until: str | Unset = UNSET,
    set_: str | Unset = UNSET,
    resumption_token: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_verb = verb.value
    params["verb"] = json_verb

    params["identifier"] = identifier

    json_metadata_prefix: str | Unset = UNSET
    if not isinstance(metadata_prefix, Unset):
        json_metadata_prefix = metadata_prefix.value

    params["metadataPrefix"] = json_metadata_prefix

    params["from"] = from_

    params["until"] = until

    params["set"] = set_

    params["resumptionToken"] = resumption_token

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/oai",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> str | None:
    if response.status_code == 200:
        response_200 = response.text
        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[str]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    verb: OaiPmhVerb,
    identifier: str | Unset = UNSET,
    metadata_prefix: OaiPmhMetadataPrefix | Unset = UNSET,
    from_: str | Unset = UNSET,
    until: str | Unset = UNSET,
    set_: str | Unset = UNSET,
    resumption_token: str | Unset = UNSET,
) -> Response[str]:
    """OAI-PMH endpoint

     [OAI-PMH 2.0](https://www.openarchives.org/OAI/openarchivesprotocol.html) endpoint providing one
    metadata record per corpus, identified as `oai:dracor.org:{corpusname}`. Records are available as
    Dublin Core (`oai_dc`) and as CMDI 1.2 (`cmdi`) using the CLARIN collection profile. The datestamp
    of a record is the time the corpus was last loaded. Sets and deleted records are not supported. As
    required by the protocol, errors are reported in the XML response with status 200.

    Args:
        verb (OaiPmhVerb):
        identifier (str | Unset):
        metadata_prefix (OaiPmhMetadataPrefix | Unset):
        from_ (str | Unset):
        until (str | Unset):
        set_ (str | Unset):
        resumption_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[str]
    """

    kwargs = _get_kwargs(
        verb=verb,
        identifier=identifier,
        metadata_prefix=metadata_prefix,
        from_=from_,
        until=until,
        set_=set_,
        resumption_token=resumption_token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    verb: OaiPmhVerb,
    identifier: str | Unset = UNSET,
    metadata_prefix: OaiPmhMetadataPrefix | Unset = UNSET,
    from_: str | Unset = UNSET,
    until: str | Unset = UNSET,
    set_: str | Unset = UNSET,
    resumption_token: str | Unset = UNSET,
) -> str | None:
    """OAI-PMH endpoint

     [OAI-PMH 2.0](https://www.openarchives.org/OAI/openarchivesprotocol.html) endpoint providing one
    metadata record per corpus, identified as `oai:dracor.org:{corpusname}`. Records are available as
    Dublin Core (`oai_dc`) and as CMDI 1.2 (`cmdi`) using the CLARIN collection profile. The datestamp
    of a record is the time the corpus was last loaded. Sets and deleted records are not supported. As
    required by the protocol, errors are reported in the XML response with status 200.

    Args:
        verb (OaiPmhVerb):
        identifier (str | Unset):
        metadata_prefix (OaiPmhMetadataPrefix | Unset):
        from_ (str | Unset):
        until (str | Unset):
        set_ (str | Unset):
        resumption_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        str
    """

    return sync_detailed(
        client=client,
        verb=verb,
        identifier=identifier,
        metadata_prefix=metadata_prefix,
        from_=from_,
        until=until,
        set_=set_,
        resumption_token=resumption_token,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    verb: OaiPmhVerb,
    identifier: str | Unset = UNSET,
    metadata_prefix: OaiPmhMetadataPrefix | Unset = UNSET,
    from_: str | Unset = UNSET,
    until: str | Unset = UNSET,
    set_: str | Unset = UNSET,
    resumption_token: str | Unset = UNSET,
) -> Response[str]:
    """OAI-PMH endpoint

     [OAI-PMH 2.0](https://www.openarchives.org/OAI/openarchivesprotocol.html) endpoint providing one
    metadata record per corpus, identified as `oai:dracor.org:{corpusname}`. Records are available as
    Dublin Core (`oai_dc`) and as CMDI 1.2 (`cmdi`) using the CLARIN collection profile. The datestamp
    of a record is the time the corpus was last loaded. Sets and deleted records are not supported. As
    required by the protocol, errors are reported in the XML response with status 200.

    Args:
        verb (OaiPmhVerb):
        identifier (str | Unset):
        metadata_prefix (OaiPmhMetadataPrefix | Unset):
        from_ (str | Unset):
        until (str | Unset):
        set_ (str | Unset):
        resumption_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[str]
    """

    kwargs = _get_kwargs(
        verb=verb,
        identifier=identifier,
        metadata_prefix=metadata_prefix,
        from_=from_,
        until=until,
        set_=set_,
        resumption_token=resumption_token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    verb: OaiPmhVerb,
    identifier: str | Unset = UNSET,
    metadata_prefix: OaiPmhMetadataPrefix | Unset = UNSET,
    from_: str | Unset = UNSET,
    until: str | Unset = UNSET,
    set_: str | Unset = UNSET,
    resumption_token: str | Unset = UNSET,
) -> str | None:
    """OAI-PMH endpoint

     [OAI-PMH 2.0](https://www.openarchives.org/OAI/openarchivesprotocol.html) endpoint providing one
    metadata record per corpus, identified as `oai:dracor.org:{corpusname}`. Records are available as
    Dublin Core (`oai_dc`) and as CMDI 1.2 (`cmdi`) using the CLARIN collection profile. The datestamp
    of a record is the time the corpus was last loaded. Sets and deleted records are not supported. As
    required by the protocol, errors are reported in the XML response with status 200.

    Args:
        verb (OaiPmhVerb):
        identifier (str | Unset):
        metadata_prefix (OaiPmhMetadataPrefix | Unset):
        from_ (str | Unset):
        until (str | Unset):
        set_ (str | Unset):
        resumption_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        str
    """

    return (
        await asyncio_detailed(
            client=client,
            verb=verb,
            identifier=identifier,
            metadata_prefix=metadata_prefix,
            from_=from_,
            until=until,
            set_=set_,
            resumption_token=resumption_token,
        )
    ).parsed
