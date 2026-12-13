from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.relation_item_in_play_metadata_type import RelationItemInPlayMetadataType

T = TypeVar("T", bound="RelationItemInPlayMetadata")


@_attrs_define
class RelationItemInPlayMetadata:
    """
    Attributes:
        directed (bool):
        type_ (RelationItemInPlayMetadataType):
        source (str):
        target (str):
    """

    directed: bool
    type_: RelationItemInPlayMetadataType
    source: str
    target: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        directed = self.directed

        type_ = self.type_.value

        source = self.source

        target = self.target

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "directed": directed,
                "type": type_,
                "source": source,
                "target": target,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        directed = d.pop("directed")

        type_ = RelationItemInPlayMetadataType(d.pop("type"))

        source = d.pop("source")

        target = d.pop("target")

        relation_item_in_play_metadata = cls(
            directed=directed,
            type_=type_,
            source=source,
            target=target,
        )

        relation_item_in_play_metadata.additional_properties = d
        return relation_item_in_play_metadata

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
