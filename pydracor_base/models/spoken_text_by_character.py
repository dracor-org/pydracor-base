from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.spoken_text_by_character_sex_type_1 import SpokenTextByCharacterSexType1
from ..models.spoken_text_by_character_sex_type_2_type_1 import (
    SpokenTextByCharacterSexType2Type1,
)
from ..models.spoken_text_by_character_sex_type_3_type_1 import (
    SpokenTextByCharacterSexType3Type1,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="SpokenTextByCharacter")


@_attrs_define
class SpokenTextByCharacter:
    """
    Attributes:
        id (str):
        label (str):
        is_group (bool):
        sex (None | SpokenTextByCharacterSexType1 | SpokenTextByCharacterSexType2Type1 |
            SpokenTextByCharacterSexType3Type1):
        roles (list[str] | None):
        text (list[str]):
        gender (str | Unset):
    """

    id: str
    label: str
    is_group: bool
    sex: (
        None
        | SpokenTextByCharacterSexType1
        | SpokenTextByCharacterSexType2Type1
        | SpokenTextByCharacterSexType3Type1
    )
    roles: list[str] | None
    text: list[str]
    gender: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        label = self.label

        is_group = self.is_group

        sex: None | str
        if (
            isinstance(self.sex, SpokenTextByCharacterSexType1)
            or isinstance(self.sex, SpokenTextByCharacterSexType2Type1)
            or isinstance(self.sex, SpokenTextByCharacterSexType3Type1)
        ):
            sex = self.sex.value
        else:
            sex = self.sex

        roles: list[str] | None
        if isinstance(self.roles, list):
            roles = self.roles

        else:
            roles = self.roles

        text = self.text

        gender = self.gender

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "label": label,
                "isGroup": is_group,
                "sex": sex,
                "roles": roles,
                "text": text,
            }
        )
        if gender is not UNSET:
            field_dict["gender"] = gender

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        label = d.pop("label")

        is_group = d.pop("isGroup")

        def _parse_sex(
            data: object,
        ) -> (
            None
            | SpokenTextByCharacterSexType1
            | SpokenTextByCharacterSexType2Type1
            | SpokenTextByCharacterSexType3Type1
        ):
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sex_type_1 = SpokenTextByCharacterSexType1(data)

                return sex_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sex_type_2_type_1 = SpokenTextByCharacterSexType2Type1(data)

                return sex_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sex_type_3_type_1 = SpokenTextByCharacterSexType3Type1(data)

                return sex_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | SpokenTextByCharacterSexType1
                | SpokenTextByCharacterSexType2Type1
                | SpokenTextByCharacterSexType3Type1,
                data,
            )

        sex = _parse_sex(d.pop("sex"))

        def _parse_roles(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                roles_type_0 = cast(list[str], data)

                return roles_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        roles = _parse_roles(d.pop("roles"))

        text = cast(list[str], d.pop("text"))

        gender = d.pop("gender", UNSET)

        spoken_text_by_character = cls(
            id=id,
            label=label,
            is_group=is_group,
            sex=sex,
            roles=roles,
            text=text,
            gender=gender,
        )

        spoken_text_by_character.additional_properties = d
        return spoken_text_by_character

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
