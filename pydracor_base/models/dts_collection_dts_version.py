from enum import StrEnum


class DtsCollectionDtsVersion(StrEnum):
    VALUE_0 = "1.0"

    def __str__(self) -> str:
        return str(self.value)
