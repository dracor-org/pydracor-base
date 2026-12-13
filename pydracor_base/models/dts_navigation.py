from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dts_navigation_dts_version import DtsNavigationDtsVersion
from ..models.dts_navigation_type import DtsNavigationType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dts_citable_unit import DtsCitableUnit
    from ..models.dts_collection_member import DtsCollectionMember


T = TypeVar("T", bound="DtsNavigation")


@_attrs_define
class DtsNavigation:
    """
    Attributes:
        context (str):
        id (str):
        type_ (DtsNavigationType):
        dts_version (DtsNavigationDtsVersion):
        resource (DtsCollectionMember):
        ref (DtsCitableUnit | Unset):
        start (DtsCitableUnit | Unset):
        end (DtsCitableUnit | Unset):
        member (list[DtsCitableUnit] | Unset):
    """

    context: str
    id: str
    type_: DtsNavigationType
    dts_version: DtsNavigationDtsVersion
    resource: DtsCollectionMember
    ref: DtsCitableUnit | Unset = UNSET
    start: DtsCitableUnit | Unset = UNSET
    end: DtsCitableUnit | Unset = UNSET
    member: list[DtsCitableUnit] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        context = self.context

        id = self.id

        type_ = self.type_.value

        dts_version = self.dts_version.value

        resource = self.resource.to_dict()

        ref: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ref, Unset):
            ref = self.ref.to_dict()

        start: dict[str, Any] | Unset = UNSET
        if not isinstance(self.start, Unset):
            start = self.start.to_dict()

        end: dict[str, Any] | Unset = UNSET
        if not isinstance(self.end, Unset):
            end = self.end.to_dict()

        member: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.member, Unset):
            member = []
            for member_item_data in self.member:
                member_item = member_item_data.to_dict()
                member.append(member_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "@context": context,
                "@id": id,
                "@type": type_,
                "dtsVersion": dts_version,
                "resource": resource,
            }
        )
        if ref is not UNSET:
            field_dict["ref"] = ref
        if start is not UNSET:
            field_dict["start"] = start
        if end is not UNSET:
            field_dict["end"] = end
        if member is not UNSET:
            field_dict["member"] = member

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.dts_citable_unit import DtsCitableUnit
        from ..models.dts_collection_member import DtsCollectionMember

        d = dict(src_dict)
        context = d.pop("@context")

        id = d.pop("@id")

        type_ = DtsNavigationType(d.pop("@type"))

        dts_version = DtsNavigationDtsVersion(d.pop("dtsVersion"))

        resource = DtsCollectionMember.from_dict(d.pop("resource"))

        _ref = d.pop("ref", UNSET)
        ref: DtsCitableUnit | Unset
        if isinstance(_ref, Unset):
            ref = UNSET
        else:
            ref = DtsCitableUnit.from_dict(_ref)

        _start = d.pop("start", UNSET)
        start: DtsCitableUnit | Unset
        if isinstance(_start, Unset):
            start = UNSET
        else:
            start = DtsCitableUnit.from_dict(_start)

        _end = d.pop("end", UNSET)
        end: DtsCitableUnit | Unset
        if isinstance(_end, Unset):
            end = UNSET
        else:
            end = DtsCitableUnit.from_dict(_end)

        _member = d.pop("member", UNSET)
        member: list[DtsCitableUnit] | Unset = UNSET
        if _member is not UNSET:
            member = []
            for member_item_data in _member:
                member_item = DtsCitableUnit.from_dict(member_item_data)

                member.append(member_item)

        dts_navigation = cls(
            context=context,
            id=id,
            type_=type_,
            dts_version=dts_version,
            resource=resource,
            ref=ref,
            start=start,
            end=end,
            member=member,
        )

        dts_navigation.additional_properties = d
        return dts_navigation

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
