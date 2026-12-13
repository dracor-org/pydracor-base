from enum import StrEnum


class InfoStatus(StrEnum):
    ALPHA = "alpha"
    BETA = "beta"
    DEV = "dev"
    STABLE = "stable"

    def __str__(self) -> str:
        return str(self.value)
