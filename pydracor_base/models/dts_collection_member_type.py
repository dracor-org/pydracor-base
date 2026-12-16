from enum import StrEnum


class DtsCollectionMemberType(StrEnum):
    COLLECTION = "Collection"
    RESOURCE = "Resource"

    def __str__(self) -> str:
        return str(self.value)
