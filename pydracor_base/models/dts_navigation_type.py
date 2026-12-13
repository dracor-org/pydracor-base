from enum import StrEnum


class DtsNavigationType(StrEnum):
    NAVIGATION = "Navigation"

    def __str__(self) -> str:
        return str(self.value)
