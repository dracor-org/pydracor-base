from enum import StrEnum


class GetDtsDocumentMediaType(StrEnum):
    APPLICATIONTEIXML = "application/tei+xml"
    TEXTPLAIN = "text/plain"

    def __str__(self) -> str:
        return str(self.value)
