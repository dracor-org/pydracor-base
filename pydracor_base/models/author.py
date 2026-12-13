from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.external_reference_resource_id import ExternalReferenceResourceId


T = TypeVar("T", bound="Author")


@_attrs_define
class Author:
    """
    Attributes:
        name (str):
        fullname (str):
        shortname (str):
        refs (list[ExternalReferenceResourceId]):
        also_known_as (list[str] | Unset):
        name_en (str | Unset):
        fullname_en (str | Unset):
        shortname_en (str | Unset):
        role (str | Unset):
    """

    name: str
    fullname: str
    shortname: str
    refs: list[ExternalReferenceResourceId]
    also_known_as: list[str] | Unset = UNSET
    name_en: str | Unset = UNSET
    fullname_en: str | Unset = UNSET
    shortname_en: str | Unset = UNSET
    role: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        fullname = self.fullname

        shortname = self.shortname

        refs = []
        for refs_item_data in self.refs:
            refs_item = refs_item_data.to_dict()
            refs.append(refs_item)

        also_known_as: list[str] | Unset = UNSET
        if not isinstance(self.also_known_as, Unset):
            also_known_as = self.also_known_as

        name_en = self.name_en

        fullname_en = self.fullname_en

        shortname_en = self.shortname_en

        role = self.role

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "fullname": fullname,
                "shortname": shortname,
                "refs": refs,
            }
        )
        if also_known_as is not UNSET:
            field_dict["alsoKnownAs"] = also_known_as
        if name_en is not UNSET:
            field_dict["nameEn"] = name_en
        if fullname_en is not UNSET:
            field_dict["fullnameEn"] = fullname_en
        if shortname_en is not UNSET:
            field_dict["shortnameEn"] = shortname_en
        if role is not UNSET:
            field_dict["role"] = role

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.external_reference_resource_id import ExternalReferenceResourceId

        d = dict(src_dict)
        name = d.pop("name")

        fullname = d.pop("fullname")

        shortname = d.pop("shortname")

        refs = []
        _refs = d.pop("refs")
        for refs_item_data in _refs:
            refs_item = ExternalReferenceResourceId.from_dict(refs_item_data)

            refs.append(refs_item)

        also_known_as = cast(list[str], d.pop("alsoKnownAs", UNSET))

        name_en = d.pop("nameEn", UNSET)

        fullname_en = d.pop("fullnameEn", UNSET)

        shortname_en = d.pop("shortnameEn", UNSET)

        role = d.pop("role", UNSET)

        author = cls(
            name=name,
            fullname=fullname,
            shortname=shortname,
            refs=refs,
            also_known_as=also_known_as,
            name_en=name_en,
            fullname_en=fullname_en,
            shortname_en=shortname_en,
            role=role,
        )

        author.additional_properties = d
        return author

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
