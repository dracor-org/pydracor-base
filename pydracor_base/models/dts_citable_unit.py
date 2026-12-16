from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dts_citable_unit_type import DtsCitableUnitType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dts_citable_unit_dublin_core import DtsCitableUnitDublinCore
    from ..models.dts_citable_unit_extensions import DtsCitableUnitExtensions


T = TypeVar("T", bound="DtsCitableUnit")


@_attrs_define
class DtsCitableUnit:
    """
    Attributes:
        identifier (str):
        type_ (DtsCitableUnitType):
        level (int):
        parent (None | str):
        cite_type (str | Unset):
        dublin_core (DtsCitableUnitDublinCore | Unset):
        extensions (DtsCitableUnitExtensions | Unset):
    """

    identifier: str
    type_: DtsCitableUnitType
    level: int
    parent: None | str
    cite_type: str | Unset = UNSET
    dublin_core: DtsCitableUnitDublinCore | Unset = UNSET
    extensions: DtsCitableUnitExtensions | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        identifier = self.identifier

        type_ = self.type_.value

        level = self.level

        parent: None | str
        parent = self.parent

        cite_type = self.cite_type

        dublin_core: dict[str, Any] | Unset = UNSET
        if not isinstance(self.dublin_core, Unset):
            dublin_core = self.dublin_core.to_dict()

        extensions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.extensions, Unset):
            extensions = self.extensions.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "identifier": identifier,
                "@type": type_,
                "level": level,
                "parent": parent,
            }
        )
        if cite_type is not UNSET:
            field_dict["citeType"] = cite_type
        if dublin_core is not UNSET:
            field_dict["dublinCore"] = dublin_core
        if extensions is not UNSET:
            field_dict["extensions"] = extensions

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.dts_citable_unit_dublin_core import DtsCitableUnitDublinCore
        from ..models.dts_citable_unit_extensions import DtsCitableUnitExtensions

        d = dict(src_dict)
        identifier = d.pop("identifier")

        type_ = DtsCitableUnitType(d.pop("@type"))

        level = d.pop("level")

        def _parse_parent(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        parent = _parse_parent(d.pop("parent"))

        cite_type = d.pop("citeType", UNSET)

        _dublin_core = d.pop("dublinCore", UNSET)
        dublin_core: DtsCitableUnitDublinCore | Unset
        if isinstance(_dublin_core, Unset):
            dublin_core = UNSET
        else:
            dublin_core = DtsCitableUnitDublinCore.from_dict(_dublin_core)

        _extensions = d.pop("extensions", UNSET)
        extensions: DtsCitableUnitExtensions | Unset
        if isinstance(_extensions, Unset):
            extensions = UNSET
        else:
            extensions = DtsCitableUnitExtensions.from_dict(_extensions)

        dts_citable_unit = cls(
            identifier=identifier,
            type_=type_,
            level=level,
            parent=parent,
            cite_type=cite_type,
            dublin_core=dublin_core,
            extensions=extensions,
        )

        dts_citable_unit.additional_properties = d
        return dts_citable_unit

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
