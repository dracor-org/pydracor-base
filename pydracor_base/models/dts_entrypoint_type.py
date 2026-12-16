from enum import StrEnum


class DtsEntrypointType(StrEnum):
    ENTRYPOINT = "EntryPoint"

    def __str__(self) -> str:
        return str(self.value)
