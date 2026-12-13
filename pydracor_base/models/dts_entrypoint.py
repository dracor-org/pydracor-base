from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dts_entrypoint_dts_version import DtsEntrypointDtsVersion
from ..models.dts_entrypoint_type import DtsEntrypointType

T = TypeVar("T", bound="DtsEntrypoint")


@_attrs_define
class DtsEntrypoint:
    """
    Attributes:
        context (str):
        id (str):
        type_ (DtsEntrypointType):
        dts_version (DtsEntrypointDtsVersion):
        collection (str):
        document (str):
        navigation (str):
    """

    context: str
    id: str
    type_: DtsEntrypointType
    dts_version: DtsEntrypointDtsVersion
    collection: str
    document: str
    navigation: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        context = self.context

        id = self.id

        type_ = self.type_.value

        dts_version = self.dts_version.value

        collection = self.collection

        document = self.document

        navigation = self.navigation

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "@context": context,
                "@id": id,
                "@type": type_,
                "dtsVersion": dts_version,
                "collection": collection,
                "document": document,
                "navigation": navigation,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        context = d.pop("@context")

        id = d.pop("@id")

        type_ = DtsEntrypointType(d.pop("@type"))

        dts_version = DtsEntrypointDtsVersion(d.pop("dtsVersion"))

        collection = d.pop("collection")

        document = d.pop("document")

        navigation = d.pop("navigation")

        dts_entrypoint = cls(
            context=context,
            id=id,
            type_=type_,
            dts_version=dts_version,
            collection=collection,
            document=document,
            navigation=navigation,
        )

        dts_entrypoint.additional_properties = d
        return dts_entrypoint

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
