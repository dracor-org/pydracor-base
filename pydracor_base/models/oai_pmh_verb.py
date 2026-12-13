from enum import StrEnum


class OaiPmhVerb(StrEnum):
    GETRECORD = "GetRecord"
    IDENTIFY = "Identify"
    LISTIDENTIFIERS = "ListIdentifiers"
    LISTMETADATAFORMATS = "ListMetadataFormats"
    LISTRECORDS = "ListRecords"
    LISTSETS = "ListSets"

    def __str__(self) -> str:
        return str(self.value)
