from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.github_webhook_body import GithubWebhookBody
from ...models.github_webhook_response_200 import GithubWebhookResponse200
from ...models.github_webhook_x_git_hub_event import GithubWebhookXGitHubEvent
from ...types import Response


def _get_kwargs(
    *,
    body: GithubWebhookBody,
    user_agent: str,
    x_git_hub_delivery: str,
    x_git_hub_event: GithubWebhookXGitHubEvent,
    x_hub_signature: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["User-Agent"] = user_agent

    headers["X-GitHub-Delivery"] = x_git_hub_delivery

    headers["X-GitHub-Event"] = str(x_git_hub_event)

    headers["X-Hub-Signature"] = x_hub_signature

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/webhook/github",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> GithubWebhookResponse200 | None:
    if response.status_code == 200:
        response_200 = GithubWebhookResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[GithubWebhookResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: GithubWebhookBody,
    user_agent: str,
    x_git_hub_delivery: str,
    x_git_hub_event: GithubWebhookXGitHubEvent,
    x_hub_signature: str,
) -> Response[GithubWebhookResponse200]:
    """GitHub Webhook

     Endpoint accepting POST requests from Github (see https://developer.github.com/webhooks/). We
    currently only handle push events on the main branch.

    Args:
        user_agent (str):
        x_git_hub_delivery (str):
        x_git_hub_event (GithubWebhookXGitHubEvent):
        x_hub_signature (str):
        body (GithubWebhookBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GithubWebhookResponse200]
    """

    kwargs = _get_kwargs(
        body=body,
        user_agent=user_agent,
        x_git_hub_delivery=x_git_hub_delivery,
        x_git_hub_event=x_git_hub_event,
        x_hub_signature=x_hub_signature,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: GithubWebhookBody,
    user_agent: str,
    x_git_hub_delivery: str,
    x_git_hub_event: GithubWebhookXGitHubEvent,
    x_hub_signature: str,
) -> GithubWebhookResponse200 | None:
    """GitHub Webhook

     Endpoint accepting POST requests from Github (see https://developer.github.com/webhooks/). We
    currently only handle push events on the main branch.

    Args:
        user_agent (str):
        x_git_hub_delivery (str):
        x_git_hub_event (GithubWebhookXGitHubEvent):
        x_hub_signature (str):
        body (GithubWebhookBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GithubWebhookResponse200
    """

    return sync_detailed(
        client=client,
        body=body,
        user_agent=user_agent,
        x_git_hub_delivery=x_git_hub_delivery,
        x_git_hub_event=x_git_hub_event,
        x_hub_signature=x_hub_signature,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: GithubWebhookBody,
    user_agent: str,
    x_git_hub_delivery: str,
    x_git_hub_event: GithubWebhookXGitHubEvent,
    x_hub_signature: str,
) -> Response[GithubWebhookResponse200]:
    """GitHub Webhook

     Endpoint accepting POST requests from Github (see https://developer.github.com/webhooks/). We
    currently only handle push events on the main branch.

    Args:
        user_agent (str):
        x_git_hub_delivery (str):
        x_git_hub_event (GithubWebhookXGitHubEvent):
        x_hub_signature (str):
        body (GithubWebhookBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GithubWebhookResponse200]
    """

    kwargs = _get_kwargs(
        body=body,
        user_agent=user_agent,
        x_git_hub_delivery=x_git_hub_delivery,
        x_git_hub_event=x_git_hub_event,
        x_hub_signature=x_hub_signature,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: GithubWebhookBody,
    user_agent: str,
    x_git_hub_delivery: str,
    x_git_hub_event: GithubWebhookXGitHubEvent,
    x_hub_signature: str,
) -> GithubWebhookResponse200 | None:
    """GitHub Webhook

     Endpoint accepting POST requests from Github (see https://developer.github.com/webhooks/). We
    currently only handle push events on the main branch.

    Args:
        user_agent (str):
        x_git_hub_delivery (str):
        x_git_hub_event (GithubWebhookXGitHubEvent):
        x_hub_signature (str):
        body (GithubWebhookBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GithubWebhookResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            user_agent=user_agent,
            x_git_hub_delivery=x_git_hub_delivery,
            x_git_hub_event=x_git_hub_event,
            x_hub_signature=x_hub_signature,
        )
    ).parsed
