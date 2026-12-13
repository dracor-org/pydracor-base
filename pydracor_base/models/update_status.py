from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateStatus")


@_attrs_define
class UpdateStatus:
    """
    Attributes:
        last_modified (datetime.datetime | Unset):
        active_loads (list[str] | Unset): Names of corpora currently being loaded via the scheduler. Only present when
            at least one load job is running; while present the database is under increased write load and content may keep
            changing for some time.
        pending_syncs (int | Unset): Number of scheduled jobs updating the data derived from the TEI documents (metrics,
            Wikidata sitelinks, RDF). Only present when at least one such job is pending; until then responses including
            this data may not reflect the latest changes.
    """

    last_modified: datetime.datetime | Unset = UNSET
    active_loads: list[str] | Unset = UNSET
    pending_syncs: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        last_modified: str | Unset = UNSET
        if not isinstance(self.last_modified, Unset):
            last_modified = self.last_modified.isoformat()

        active_loads: list[str] | Unset = UNSET
        if not isinstance(self.active_loads, Unset):
            active_loads = self.active_loads

        pending_syncs = self.pending_syncs

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if last_modified is not UNSET:
            field_dict["lastModified"] = last_modified
        if active_loads is not UNSET:
            field_dict["activeLoads"] = active_loads
        if pending_syncs is not UNSET:
            field_dict["pendingSyncs"] = pending_syncs

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _last_modified = d.pop("lastModified", UNSET)
        last_modified: datetime.datetime | Unset
        if isinstance(_last_modified, Unset):
            last_modified = UNSET
        else:
            last_modified = datetime.datetime.fromisoformat(_last_modified)

        active_loads = cast(list[str], d.pop("activeLoads", UNSET))

        pending_syncs = d.pop("pendingSyncs", UNSET)

        update_status = cls(
            last_modified=last_modified,
            active_loads=active_loads,
            pending_syncs=pending_syncs,
        )

        update_status.additional_properties = d
        return update_status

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
