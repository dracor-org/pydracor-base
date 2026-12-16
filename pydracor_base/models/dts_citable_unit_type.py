from enum import StrEnum


class DtsCitableUnitType(StrEnum):
    CITABLEUNIT = "CitableUnit"

    def __str__(self) -> str:
        return str(self.value)
