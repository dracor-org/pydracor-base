from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PostCorporaJsonBody")


@_attrs_define
class PostCorporaJsonBody:
    """
    Attributes:
        name (str): corpus name (lower case ASCII letters only)
        title (str): corpus title
        repository (str | Unset): repository URL
        archive (str | Unset): URL of ZIP archive containing TEI files of the corpus
            The TEI files are expected to be placed in a `tei` subdirectory. Other files will be ignored when loading the
            archive.
    """

    name: str
    title: str
    repository: str | Unset = UNSET
    archive: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        title = self.title

        repository = self.repository

        archive = self.archive

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "title": title,
            }
        )
        if repository is not UNSET:
            field_dict["repository"] = repository
        if archive is not UNSET:
            field_dict["archive"] = archive

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name")

        title = d.pop("title")

        repository = d.pop("repository", UNSET)

        archive = d.pop("archive", UNSET)

        post_corpora_json_body = cls(
            name=name,
            title=title,
            repository=repository,
            archive=archive,
        )

        post_corpora_json_body.additional_properties = d
        return post_corpora_json_body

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
