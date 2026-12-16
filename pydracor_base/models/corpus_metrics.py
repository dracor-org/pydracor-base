from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.word_counts import WordCounts


T = TypeVar("T", bound="CorpusMetrics")


@_attrs_define
class CorpusMetrics:
    """
    Attributes:
        characters (int):
        male (int):
        female (int):
        stage (int):
        sp (int):
        text (int):
        plays (int):
        wordcount (WordCounts):
        updated (None | str): When the metrics of the corpus were last updated, `null` for a corpus without plays
    """

    characters: int
    male: int
    female: int
    stage: int
    sp: int
    text: int
    plays: int
    wordcount: WordCounts
    updated: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        characters = self.characters

        male = self.male

        female = self.female

        stage = self.stage

        sp = self.sp

        text = self.text

        plays = self.plays

        wordcount = self.wordcount.to_dict()

        updated: None | str
        updated = self.updated

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "characters": characters,
                "male": male,
                "female": female,
                "stage": stage,
                "sp": sp,
                "text": text,
                "plays": plays,
                "wordcount": wordcount,
                "updated": updated,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.word_counts import WordCounts

        d = dict(src_dict)
        characters = d.pop("characters")

        male = d.pop("male")

        female = d.pop("female")

        stage = d.pop("stage")

        sp = d.pop("sp")

        text = d.pop("text")

        plays = d.pop("plays")

        wordcount = WordCounts.from_dict(d.pop("wordcount"))

        def _parse_updated(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        updated = _parse_updated(d.pop("updated"))

        corpus_metrics = cls(
            characters=characters,
            male=male,
            female=female,
            stage=stage,
            sp=sp,
            text=text,
            plays=plays,
            wordcount=wordcount,
            updated=updated,
        )

        corpus_metrics.additional_properties = d
        return corpus_metrics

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
