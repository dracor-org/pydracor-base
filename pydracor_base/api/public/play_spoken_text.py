from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.play_spoken_text_sex import PlaySpokenTextSex
from ...types import UNSET, Response, Unset


def _get_kwargs(
    corpusname: str,
    playname: str,
    *,
    sex: PlaySpokenTextSex | Unset = UNSET,
    role: str | Unset = UNSET,
    relation: str | Unset = UNSET,
    relation_active: str | Unset = UNSET,
    relation_passive: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_sex: str | Unset = UNSET
    if not isinstance(sex, Unset):
        json_sex = sex.value

    params["sex"] = json_sex

    params["role"] = role

    params["relation"] = relation

    params["relation-active"] = relation_active

    params["relation-passive"] = relation_passive

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/corpora/{corpusname}/plays/{playname}/spoken-text".format(
            corpusname=quote(str(corpusname), safe=""),
            playname=quote(str(playname), safe=""),
        ),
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
    corpusname: str,
    playname: str,
    *,
    client: AuthenticatedClient | Client,
    sex: PlaySpokenTextSex | Unset = UNSET,
    role: str | Unset = UNSET,
    relation: str | Unset = UNSET,
    relation_active: str | Unset = UNSET,
    relation_passive: str | Unset = UNSET,
) -> Response[Any | str]:
    """Get spoken text of a play (excluding stage directions)

     The lines or paragraphs of text to include can be filtered by the
    gender, role or relation of the speakers.

    Note that the response may be empty when you use filter parameters and
    there is no speaker matching the filter

    Args:
        corpusname (str):
        playname (str):
        sex (PlaySpokenTextSex | Unset):
        role (str | Unset):
        relation (str | Unset):
        relation_active (str | Unset):
        relation_passive (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | str]
    """

    kwargs = _get_kwargs(
        corpusname=corpusname,
        playname=playname,
        sex=sex,
        role=role,
        relation=relation,
        relation_active=relation_active,
        relation_passive=relation_passive,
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
    sex: PlaySpokenTextSex | Unset = UNSET,
    role: str | Unset = UNSET,
    relation: str | Unset = UNSET,
    relation_active: str | Unset = UNSET,
    relation_passive: str | Unset = UNSET,
) -> Any | str | None:
    """Get spoken text of a play (excluding stage directions)

     The lines or paragraphs of text to include can be filtered by the
    gender, role or relation of the speakers.

    Note that the response may be empty when you use filter parameters and
    there is no speaker matching the filter

    Args:
        corpusname (str):
        playname (str):
        sex (PlaySpokenTextSex | Unset):
        role (str | Unset):
        relation (str | Unset):
        relation_active (str | Unset):
        relation_passive (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | str
    """

    return sync_detailed(
        corpusname=corpusname,
        playname=playname,
        client=client,
        sex=sex,
        role=role,
        relation=relation,
        relation_active=relation_active,
        relation_passive=relation_passive,
    ).parsed


async def asyncio_detailed(
    corpusname: str,
    playname: str,
    *,
    client: AuthenticatedClient | Client,
    sex: PlaySpokenTextSex | Unset = UNSET,
    role: str | Unset = UNSET,
    relation: str | Unset = UNSET,
    relation_active: str | Unset = UNSET,
    relation_passive: str | Unset = UNSET,
) -> Response[Any | str]:
    """Get spoken text of a play (excluding stage directions)

     The lines or paragraphs of text to include can be filtered by the
    gender, role or relation of the speakers.

    Note that the response may be empty when you use filter parameters and
    there is no speaker matching the filter

    Args:
        corpusname (str):
        playname (str):
        sex (PlaySpokenTextSex | Unset):
        role (str | Unset):
        relation (str | Unset):
        relation_active (str | Unset):
        relation_passive (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | str]
    """

    kwargs = _get_kwargs(
        corpusname=corpusname,
        playname=playname,
        sex=sex,
        role=role,
        relation=relation,
        relation_active=relation_active,
        relation_passive=relation_passive,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    corpusname: str,
    playname: str,
    *,
    client: AuthenticatedClient | Client,
    sex: PlaySpokenTextSex | Unset = UNSET,
    role: str | Unset = UNSET,
    relation: str | Unset = UNSET,
    relation_active: str | Unset = UNSET,
    relation_passive: str | Unset = UNSET,
) -> Any | str | None:
    """Get spoken text of a play (excluding stage directions)

     The lines or paragraphs of text to include can be filtered by the
    gender, role or relation of the speakers.

    Note that the response may be empty when you use filter parameters and
    there is no speaker matching the filter

    Args:
        corpusname (str):
        playname (str):
        sex (PlaySpokenTextSex | Unset):
        role (str | Unset):
        relation (str | Unset):
        relation_active (str | Unset):
        relation_passive (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | str
    """

    return (
        await asyncio_detailed(
            corpusname=corpusname,
            playname=playname,
            client=client,
            sex=sex,
            role=role,
            relation=relation,
            relation_active=relation_active,
            relation_passive=relation_passive,
        )
    ).parsed
