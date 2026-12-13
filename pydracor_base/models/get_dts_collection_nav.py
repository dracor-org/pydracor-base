from enum import StrEnum


class GetDtsCollectionNav(StrEnum):
    CHILDREN = "children"
    PARENTS = "parents"

    def __str__(self) -> str:
        return str(self.value)
