from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.character_in_play_metadata_sex_type_1 import (
    CharacterInPlayMetadataSexType1,
)
from ..models.character_in_play_metadata_sex_type_2_type_1 import (
    CharacterInPlayMetadataSexType2Type1,
)
from ..models.character_in_play_metadata_sex_type_3_type_1 import (
    CharacterInPlayMetadataSexType3Type1,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CharacterInPlayMetadata")


@_attrs_define
class CharacterInPlayMetadata:
    """
    Attributes:
        id (str):
        name (None | str):
        is_group (bool):
        sex (CharacterInPlayMetadataSexType1 | CharacterInPlayMetadataSexType2Type1 |
            CharacterInPlayMetadataSexType3Type1 | None):
        gender (str | Unset):
        role (str | Unset):
        wikidata_id (str | Unset):
    """

    id: str
    name: None | str
    is_group: bool
    sex: (
        CharacterInPlayMetadataSexType1
        | CharacterInPlayMetadataSexType2Type1
        | CharacterInPlayMetadataSexType3Type1
        | None
    )
    gender: str | Unset = UNSET
    role: str | Unset = UNSET
    wikidata_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name: None | str
        name = self.name

        is_group = self.is_group

        sex: None | str
        if (
            isinstance(self.sex, CharacterInPlayMetadataSexType1)
            or isinstance(self.sex, CharacterInPlayMetadataSexType2Type1)
            or isinstance(self.sex, CharacterInPlayMetadataSexType3Type1)
        ):
            sex = self.sex.value
        else:
            sex = self.sex

        gender = self.gender

        role = self.role

        wikidata_id = self.wikidata_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "isGroup": is_group,
                "sex": sex,
            }
        )
        if gender is not UNSET:
            field_dict["gender"] = gender
        if role is not UNSET:
            field_dict["role"] = role
        if wikidata_id is not UNSET:
            field_dict["wikidataId"] = wikidata_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        is_group = d.pop("isGroup")

        def _parse_sex(
            data: object,
        ) -> (
            CharacterInPlayMetadataSexType1
            | CharacterInPlayMetadataSexType2Type1
            | CharacterInPlayMetadataSexType3Type1
            | None
        ):
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sex_type_1 = CharacterInPlayMetadataSexType1(data)

                return sex_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sex_type_2_type_1 = CharacterInPlayMetadataSexType2Type1(data)

                return sex_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sex_type_3_type_1 = CharacterInPlayMetadataSexType3Type1(data)

                return sex_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                CharacterInPlayMetadataSexType1
                | CharacterInPlayMetadataSexType2Type1
                | CharacterInPlayMetadataSexType3Type1
                | None,
                data,
            )

        sex = _parse_sex(d.pop("sex"))

        gender = d.pop("gender", UNSET)

        role = d.pop("role", UNSET)

        wikidata_id = d.pop("wikidataId", UNSET)

        character_in_play_metadata = cls(
            id=id,
            name=name,
            is_group=is_group,
            sex=sex,
            gender=gender,
            role=role,
            wikidata_id=wikidata_id,
        )

        character_in_play_metadata.additional_properties = d
        return character_in_play_metadata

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
