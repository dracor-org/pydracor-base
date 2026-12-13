from enum import StrEnum


class RelationItemInPlayMetadataType(StrEnum):
    ASSOCIATED_WITH = "associated_with"
    FRIENDS = "friends"
    LOVER_OF = "lover_of"
    PARENT_OF = "parent_of"
    RELATED_WITH = "related_with"
    SIBLINGS = "siblings"
    SPOUSES = "spouses"

    def __str__(self) -> str:
        return str(self.value)
