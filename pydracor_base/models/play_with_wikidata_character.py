from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PlayWithWikidataCharacter")


@_attrs_define
class PlayWithWikidataCharacter:
    """
    Attributes:
        id (str):
        uri (str):
        title (str):
        authors (list[str]):
        character_id (str):
        character_name (str):
    """

    id: str
    uri: str
    title: str
    authors: list[str]
    character_id: str
    character_name: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        uri = self.uri

        title = self.title

        authors = self.authors

        character_id = self.character_id

        character_name = self.character_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "uri": uri,
                "title": title,
                "authors": authors,
                "characterId": character_id,
                "characterName": character_name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        uri = d.pop("uri")

        title = d.pop("title")

        authors = cast(list[str], d.pop("authors"))

        character_id = d.pop("characterId")

        character_name = d.pop("characterName")

        play_with_wikidata_character = cls(
            id=id,
            uri=uri,
            title=title,
            authors=authors,
            character_id=character_id,
            character_name=character_name,
        )

        play_with_wikidata_character.additional_properties = d
        return play_with_wikidata_character

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
