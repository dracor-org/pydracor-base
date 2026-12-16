from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.corpus_metrics import CorpusMetrics


T = TypeVar("T", bound="CorpusInCorpora")


@_attrs_define
class CorpusInCorpora:
    """
    Attributes:
        uri (str):
        name (str):
        title (str):
        acronym (str):
        commit (str | Unset):
        description (str | Unset):
        licence (str | Unset):
        licence_url (str | Unset):
        repository (str | Unset):
        metrics (CorpusMetrics | Unset):
    """

    uri: str
    name: str
    title: str
    acronym: str
    commit: str | Unset = UNSET
    description: str | Unset = UNSET
    licence: str | Unset = UNSET
    licence_url: str | Unset = UNSET
    repository: str | Unset = UNSET
    metrics: CorpusMetrics | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uri = self.uri

        name = self.name

        title = self.title

        acronym = self.acronym

        commit = self.commit

        description = self.description

        licence = self.licence

        licence_url = self.licence_url

        repository = self.repository

        metrics: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metrics, Unset):
            metrics = self.metrics.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uri": uri,
                "name": name,
                "title": title,
                "acronym": acronym,
            }
        )
        if commit is not UNSET:
            field_dict["commit"] = commit
        if description is not UNSET:
            field_dict["description"] = description
        if licence is not UNSET:
            field_dict["licence"] = licence
        if licence_url is not UNSET:
            field_dict["licenceUrl"] = licence_url
        if repository is not UNSET:
            field_dict["repository"] = repository
        if metrics is not UNSET:
            field_dict["metrics"] = metrics

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.corpus_metrics import CorpusMetrics

        d = dict(src_dict)
        uri = d.pop("uri")

        name = d.pop("name")

        title = d.pop("title")

        acronym = d.pop("acronym")

        commit = d.pop("commit", UNSET)

        description = d.pop("description", UNSET)

        licence = d.pop("licence", UNSET)

        licence_url = d.pop("licenceUrl", UNSET)

        repository = d.pop("repository", UNSET)

        _metrics = d.pop("metrics", UNSET)
        metrics: CorpusMetrics | Unset
        if isinstance(_metrics, Unset):
            metrics = UNSET
        else:
            metrics = CorpusMetrics.from_dict(_metrics)

        corpus_in_corpora = cls(
            uri=uri,
            name=name,
            title=title,
            acronym=acronym,
            commit=commit,
            description=description,
            licence=licence,
            licence_url=licence_url,
            repository=repository,
            metrics=metrics,
        )

        corpus_in_corpora.additional_properties = d
        return corpus_in_corpora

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
