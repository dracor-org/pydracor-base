from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.info_status import InfoStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.metrics_service import MetricsService


T = TypeVar("T", bound="Info")


@_attrs_define
class Info:
    """
    Attributes:
        name (str):
        version (str):
        status (InfoStatus): Development stage derived from the version: `stable` for releases without suffix, `beta`
            for `-beta[.n]` and `-rc[.n]` pre-releases, `alpha` for `-alpha[.n]` pre-releases and `dev` for development
            builds.
        existdb (str):
        base (str):
        openapi (str):
        metrics_service (MetricsService | Unset): Name and versions of a DraCor metrics service
    """

    name: str
    version: str
    status: InfoStatus
    existdb: str
    base: str
    openapi: str
    metrics_service: MetricsService | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        version = self.version

        status = self.status.value

        existdb = self.existdb

        base = self.base

        openapi = self.openapi

        metrics_service: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metrics_service, Unset):
            metrics_service = self.metrics_service.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "version": version,
                "status": status,
                "existdb": existdb,
                "base": base,
                "openapi": openapi,
            }
        )
        if metrics_service is not UNSET:
            field_dict["metricsService"] = metrics_service

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.metrics_service import MetricsService

        d = dict(src_dict)
        name = d.pop("name")

        version = d.pop("version")

        status = InfoStatus(d.pop("status"))

        existdb = d.pop("existdb")

        base = d.pop("base")

        openapi = d.pop("openapi")

        _metrics_service = d.pop("metricsService", UNSET)
        metrics_service: MetricsService | Unset
        if isinstance(_metrics_service, Unset):
            metrics_service = UNSET
        else:
            metrics_service = MetricsService.from_dict(_metrics_service)

        info = cls(
            name=name,
            version=version,
            status=status,
            existdb=existdb,
            base=base,
            openapi=openapi,
            metrics_service=metrics_service,
        )

        info.additional_properties = d
        return info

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
