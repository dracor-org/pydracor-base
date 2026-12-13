from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.play_in_corpus import PlayInCorpus


T = TypeVar("T", bound="Corpus")


@_attrs_define
class Corpus:
    """
    Attributes:
        name (str):
        title (str):
        acronym (str):
        description (str | Unset):
        commit (str | Unset):
        repository (str | Unset):
        licence (str | Unset):
        licence_url (str | Unset):
        plays (list[PlayInCorpus] | Unset):
    """

    name: str
    title: str
    acronym: str
    description: str | Unset = UNSET
    commit: str | Unset = UNSET
    repository: str | Unset = UNSET
    licence: str | Unset = UNSET
    licence_url: str | Unset = UNSET
    plays: list[PlayInCorpus] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        title = self.title

        acronym = self.acronym

        description = self.description

        commit = self.commit

        repository = self.repository

        licence = self.licence

        licence_url = self.licence_url

        plays: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.plays, Unset):
            plays = []
            for plays_item_data in self.plays:
                plays_item = plays_item_data.to_dict()
                plays.append(plays_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "title": title,
                "acronym": acronym,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if commit is not UNSET:
            field_dict["commit"] = commit
        if repository is not UNSET:
            field_dict["repository"] = repository
        if licence is not UNSET:
            field_dict["licence"] = licence
        if licence_url is not UNSET:
            field_dict["licenceUrl"] = licence_url
        if plays is not UNSET:
            field_dict["plays"] = plays

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.play_in_corpus import PlayInCorpus

        d = dict(src_dict)
        name = d.pop("name")

        title = d.pop("title")

        acronym = d.pop("acronym")

        description = d.pop("description", UNSET)

        commit = d.pop("commit", UNSET)

        repository = d.pop("repository", UNSET)

        licence = d.pop("licence", UNSET)

        licence_url = d.pop("licenceUrl", UNSET)

        _plays = d.pop("plays", UNSET)
        plays: list[PlayInCorpus] | Unset = UNSET
        if _plays is not UNSET:
            plays = []
            for plays_item_data in _plays:
                plays_item = PlayInCorpus.from_dict(plays_item_data)

                plays.append(plays_item)

        corpus = cls(
            name=name,
            title=title,
            acronym=acronym,
            description=description,
            commit=commit,
            repository=repository,
            licence=licence,
            licence_url=licence_url,
            plays=plays,
        )

        corpus.additional_properties = d
        return corpus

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
