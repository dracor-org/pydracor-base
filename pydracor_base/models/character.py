from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.character_sex_type_1 import CharacterSexType1
from ..models.character_sex_type_2_type_1 import CharacterSexType2Type1
from ..models.character_sex_type_3_type_1 import CharacterSexType3Type1
from ..types import UNSET, Unset

T = TypeVar("T", bound="Character")


@_attrs_define
class Character:
    """
    Attributes:
        id (str):
        name (None | str):
        is_group (bool):
        sex (CharacterSexType1 | CharacterSexType2Type1 | CharacterSexType3Type1 | None):
        betweenness (float | None):
        closeness (float | None):
        degree (int | None):
        eigenvector (float | None):
        num_of_scenes (int):
        num_of_speech_acts (int):
        num_of_words (int):
        weighted_degree (int | None):
        gender (str | Unset):
        role (str | Unset):
        wikidata_id (str | Unset):
    """

    id: str
    name: None | str
    is_group: bool
    sex: CharacterSexType1 | CharacterSexType2Type1 | CharacterSexType3Type1 | None
    betweenness: float | None
    closeness: float | None
    degree: int | None
    eigenvector: float | None
    num_of_scenes: int
    num_of_speech_acts: int
    num_of_words: int
    weighted_degree: int | None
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
            isinstance(self.sex, CharacterSexType1)
            or isinstance(self.sex, CharacterSexType2Type1)
            or isinstance(self.sex, CharacterSexType3Type1)
        ):
            sex = self.sex.value
        else:
            sex = self.sex

        betweenness: float | None
        betweenness = self.betweenness

        closeness: float | None
        closeness = self.closeness

        degree: int | None
        degree = self.degree

        eigenvector: float | None
        eigenvector = self.eigenvector

        num_of_scenes = self.num_of_scenes

        num_of_speech_acts = self.num_of_speech_acts

        num_of_words = self.num_of_words

        weighted_degree: int | None
        weighted_degree = self.weighted_degree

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
                "betweenness": betweenness,
                "closeness": closeness,
                "degree": degree,
                "eigenvector": eigenvector,
                "numOfScenes": num_of_scenes,
                "numOfSpeechActs": num_of_speech_acts,
                "numOfWords": num_of_words,
                "weightedDegree": weighted_degree,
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
        ) -> CharacterSexType1 | CharacterSexType2Type1 | CharacterSexType3Type1 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sex_type_1 = CharacterSexType1(data)

                return sex_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sex_type_2_type_1 = CharacterSexType2Type1(data)

                return sex_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sex_type_3_type_1 = CharacterSexType3Type1(data)

                return sex_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                CharacterSexType1
                | CharacterSexType2Type1
                | CharacterSexType3Type1
                | None,
                data,
            )

        sex = _parse_sex(d.pop("sex"))

        def _parse_betweenness(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        betweenness = _parse_betweenness(d.pop("betweenness"))

        def _parse_closeness(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        closeness = _parse_closeness(d.pop("closeness"))

        def _parse_degree(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        degree = _parse_degree(d.pop("degree"))

        def _parse_eigenvector(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        eigenvector = _parse_eigenvector(d.pop("eigenvector"))

        num_of_scenes = d.pop("numOfScenes")

        num_of_speech_acts = d.pop("numOfSpeechActs")

        num_of_words = d.pop("numOfWords")

        def _parse_weighted_degree(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        weighted_degree = _parse_weighted_degree(d.pop("weightedDegree"))

        gender = d.pop("gender", UNSET)

        role = d.pop("role", UNSET)

        wikidata_id = d.pop("wikidataId", UNSET)

        character = cls(
            id=id,
            name=name,
            is_group=is_group,
            sex=sex,
            betweenness=betweenness,
            closeness=closeness,
            degree=degree,
            eigenvector=eigenvector,
            num_of_scenes=num_of_scenes,
            num_of_speech_acts=num_of_speech_acts,
            num_of_words=num_of_words,
            weighted_degree=weighted_degree,
            gender=gender,
            role=role,
            wikidata_id=wikidata_id,
        )

        character.additional_properties = d
        return character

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
