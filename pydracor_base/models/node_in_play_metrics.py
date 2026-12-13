from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="NodeInPlayMetrics")


@_attrs_define
class NodeInPlayMetrics:
    """
    Attributes:
        id (str):
        betweenness (float):
        closeness (float):
        degree (int):
        eigenvector (float | None):
        weighted_degree (int):
    """

    id: str
    betweenness: float
    closeness: float
    degree: int
    eigenvector: float | None
    weighted_degree: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        betweenness = self.betweenness

        closeness = self.closeness

        degree = self.degree

        eigenvector: float | None
        eigenvector = self.eigenvector

        weighted_degree = self.weighted_degree

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "betweenness": betweenness,
                "closeness": closeness,
                "degree": degree,
                "eigenvector": eigenvector,
                "weightedDegree": weighted_degree,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        betweenness = d.pop("betweenness")

        closeness = d.pop("closeness")

        degree = d.pop("degree")

        def _parse_eigenvector(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        eigenvector = _parse_eigenvector(d.pop("eigenvector"))

        weighted_degree = d.pop("weightedDegree")

        node_in_play_metrics = cls(
            id=id,
            betweenness=betweenness,
            closeness=closeness,
            degree=degree,
            eigenvector=eigenvector,
            weighted_degree=weighted_degree,
        )

        node_in_play_metrics.additional_properties = d
        return node_in_play_metrics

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
