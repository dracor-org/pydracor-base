from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.play_with_wikidata_character import PlayWithWikidataCharacter


T = TypeVar("T", bound="WikidataCharacterWithPlays")


@_attrs_define
class WikidataCharacterWithPlays:
    """
    Attributes:
        id (str): Wikidata ID (e.g. Q130890)
        count (int): Number of plays containing this character
        plays (list[PlayWithWikidataCharacter]):
    """

    id: str
    count: int
    plays: list[PlayWithWikidataCharacter]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        count = self.count

        plays = []
        for plays_item_data in self.plays:
            plays_item = plays_item_data.to_dict()
            plays.append(plays_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "count": count,
                "plays": plays,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.play_with_wikidata_character import PlayWithWikidataCharacter

        d = dict(src_dict)
        id = d.pop("id")

        count = d.pop("count")

        plays = []
        _plays = d.pop("plays")
        for plays_item_data in _plays:
            plays_item = PlayWithWikidataCharacter.from_dict(plays_item_data)

            plays.append(plays_item)

        wikidata_character_with_plays = cls(
            id=id,
            count=count,
            plays=plays,
        )

        wikidata_character_with_plays.additional_properties = d
        return wikidata_character_with_plays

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
