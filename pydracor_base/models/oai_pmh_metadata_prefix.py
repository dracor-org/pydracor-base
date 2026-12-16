from enum import StrEnum


class OaiPmhMetadataPrefix(StrEnum):
    CMDI = "cmdi"
    OAI_DC = "oai_dc"

    def __str__(self) -> str:
        return str(self.value)
