from enum import StrEnum


class ListCorporaInclude(StrEnum):
    METRICS = "metrics"

    def __str__(self) -> str:
        return str(self.value)
