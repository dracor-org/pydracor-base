from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SegmentItemInPlayMetadata")


@_attrs_define
class SegmentItemInPlayMetadata:
    """
    Attributes:
        type_ (None | str):
        number (int):
        title (str | Unset):
        speakers (list[str] | Unset):
    """

    type_: None | str
    number: int
    title: str | Unset = UNSET
    speakers: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_: None | str
        type_ = self.type_

        number = self.number

        title = self.title

        speakers: list[str] | Unset = UNSET
        if not isinstance(self.speakers, Unset):
            speakers = self.speakers

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "number": number,
            }
        )
        if title is not UNSET:
            field_dict["title"] = title
        if speakers is not UNSET:
            field_dict["speakers"] = speakers

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_type_(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        type_ = _parse_type_(d.pop("type"))

        number = d.pop("number")

        title = d.pop("title", UNSET)

        speakers = cast(list[str], d.pop("speakers", UNSET))

        segment_item_in_play_metadata = cls(
            type_=type_,
            number=number,
            title=title,
            speakers=speakers,
        )

        segment_item_in_play_metadata.additional_properties = d
        return segment_item_in_play_metadata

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
