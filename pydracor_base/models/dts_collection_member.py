from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dts_collection_member_type import DtsCollectionMemberType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dts_collection_member_citation_trees_item import (
        DtsCollectionMemberCitationTreesItem,
    )
    from ..models.dts_collection_member_dublin_core import DtsCollectionMemberDublinCore
    from ..models.dts_collection_member_extensions import DtsCollectionMemberExtensions


T = TypeVar("T", bound="DtsCollectionMember")


@_attrs_define
class DtsCollectionMember:
    """
    Attributes:
        id (str):
        type_ (DtsCollectionMemberType):
        title (str):
        total_parents (int):
        collection (str):
        description (str | Unset):
        total_children (int | Unset):
        navigation (str | Unset):
        document (str | Unset):
        download (str | Unset):
        media_types (list[str] | Unset):
        dublin_core (DtsCollectionMemberDublinCore | Unset):
        extensions (DtsCollectionMemberExtensions | Unset):
        citation_trees (list[DtsCollectionMemberCitationTreesItem] | Unset):
    """

    id: str
    type_: DtsCollectionMemberType
    title: str
    total_parents: int
    collection: str
    description: str | Unset = UNSET
    total_children: int | Unset = UNSET
    navigation: str | Unset = UNSET
    document: str | Unset = UNSET
    download: str | Unset = UNSET
    media_types: list[str] | Unset = UNSET
    dublin_core: DtsCollectionMemberDublinCore | Unset = UNSET
    extensions: DtsCollectionMemberExtensions | Unset = UNSET
    citation_trees: list[DtsCollectionMemberCitationTreesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        type_ = self.type_.value

        title = self.title

        total_parents = self.total_parents

        collection = self.collection

        description = self.description

        total_children = self.total_children

        navigation = self.navigation

        document = self.document

        download = self.download

        media_types: list[str] | Unset = UNSET
        if not isinstance(self.media_types, Unset):
            media_types = self.media_types

        dublin_core: dict[str, Any] | Unset = UNSET
        if not isinstance(self.dublin_core, Unset):
            dublin_core = self.dublin_core.to_dict()

        extensions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.extensions, Unset):
            extensions = self.extensions.to_dict()

        citation_trees: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.citation_trees, Unset):
            citation_trees = []
            for citation_trees_item_data in self.citation_trees:
                citation_trees_item = citation_trees_item_data.to_dict()
                citation_trees.append(citation_trees_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "@id": id,
                "@type": type_,
                "title": title,
                "totalParents": total_parents,
                "collection": collection,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if total_children is not UNSET:
            field_dict["totalChildren"] = total_children
        if navigation is not UNSET:
            field_dict["navigation"] = navigation
        if document is not UNSET:
            field_dict["document"] = document
        if download is not UNSET:
            field_dict["download"] = download
        if media_types is not UNSET:
            field_dict["mediaTypes"] = media_types
        if dublin_core is not UNSET:
            field_dict["dublinCore"] = dublin_core
        if extensions is not UNSET:
            field_dict["extensions"] = extensions
        if citation_trees is not UNSET:
            field_dict["citationTrees"] = citation_trees

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.dts_collection_member_citation_trees_item import (
            DtsCollectionMemberCitationTreesItem,
        )
        from ..models.dts_collection_member_dublin_core import (
            DtsCollectionMemberDublinCore,
        )
        from ..models.dts_collection_member_extensions import (
            DtsCollectionMemberExtensions,
        )

        d = dict(src_dict)
        id = d.pop("@id")

        type_ = DtsCollectionMemberType(d.pop("@type"))

        title = d.pop("title")

        total_parents = d.pop("totalParents")

        collection = d.pop("collection")

        description = d.pop("description", UNSET)

        total_children = d.pop("totalChildren", UNSET)

        navigation = d.pop("navigation", UNSET)

        document = d.pop("document", UNSET)

        download = d.pop("download", UNSET)

        media_types = cast(list[str], d.pop("mediaTypes", UNSET))

        _dublin_core = d.pop("dublinCore", UNSET)
        dublin_core: DtsCollectionMemberDublinCore | Unset
        if isinstance(_dublin_core, Unset):
            dublin_core = UNSET
        else:
            dublin_core = DtsCollectionMemberDublinCore.from_dict(_dublin_core)

        _extensions = d.pop("extensions", UNSET)
        extensions: DtsCollectionMemberExtensions | Unset
        if isinstance(_extensions, Unset):
            extensions = UNSET
        else:
            extensions = DtsCollectionMemberExtensions.from_dict(_extensions)

        _citation_trees = d.pop("citationTrees", UNSET)
        citation_trees: list[DtsCollectionMemberCitationTreesItem] | Unset = UNSET
        if _citation_trees is not UNSET:
            citation_trees = []
            for citation_trees_item_data in _citation_trees:
                citation_trees_item = DtsCollectionMemberCitationTreesItem.from_dict(
                    citation_trees_item_data
                )

                citation_trees.append(citation_trees_item)

        dts_collection_member = cls(
            id=id,
            type_=type_,
            title=title,
            total_parents=total_parents,
            collection=collection,
            description=description,
            total_children=total_children,
            navigation=navigation,
            document=document,
            download=download,
            media_types=media_types,
            dublin_core=dublin_core,
            extensions=extensions,
            citation_trees=citation_trees,
        )

        dts_collection_member.additional_properties = d
        return dts_collection_member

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
