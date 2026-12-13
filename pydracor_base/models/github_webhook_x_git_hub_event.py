from enum import StrEnum


class GithubWebhookXGitHubEvent(StrEnum):
    PUSH = "push"

    def __str__(self) -> str:
        return str(self.value)
