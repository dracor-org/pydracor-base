from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.metrics_service import MetricsService
    from ..models.node_in_play_metrics import NodeInPlayMetrics


T = TypeVar("T", bound="PlayMetrics")


@_attrs_define
class PlayMetrics:
    """
    Attributes:
        id (str):
        name (str):
        corpus (str):
        nodes (list[NodeInPlayMetrics]):
        average_clustering (float):
        average_degree (float):
        average_path_length (float):
        density (float):
        diameter (int):
        max_degree (int):
        max_degree_ids (list[str]):
        num_connected_components (int):
        num_edges (int):
        size (int):
        wikipedia_link_count (int | None):
        updated (datetime.datetime | Unset): When the metrics of the play were last calculated
        metrics_service (MetricsService | Unset): Name and versions of a DraCor metrics service
    """

    id: str
    name: str
    corpus: str
    nodes: list[NodeInPlayMetrics]
    average_clustering: float
    average_degree: float
    average_path_length: float
    density: float
    diameter: int
    max_degree: int
    max_degree_ids: list[str]
    num_connected_components: int
    num_edges: int
    size: int
    wikipedia_link_count: int | None
    updated: datetime.datetime | Unset = UNSET
    metrics_service: MetricsService | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        corpus = self.corpus

        nodes = []
        for nodes_item_data in self.nodes:
            nodes_item = nodes_item_data.to_dict()
            nodes.append(nodes_item)

        average_clustering = self.average_clustering

        average_degree = self.average_degree

        average_path_length = self.average_path_length

        density = self.density

        diameter = self.diameter

        max_degree = self.max_degree

        max_degree_ids = self.max_degree_ids

        num_connected_components = self.num_connected_components

        num_edges = self.num_edges

        size = self.size

        wikipedia_link_count: int | None
        wikipedia_link_count = self.wikipedia_link_count

        updated: str | Unset = UNSET
        if not isinstance(self.updated, Unset):
            updated = self.updated.isoformat()

        metrics_service: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metrics_service, Unset):
            metrics_service = self.metrics_service.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "corpus": corpus,
                "nodes": nodes,
                "averageClustering": average_clustering,
                "averageDegree": average_degree,
                "averagePathLength": average_path_length,
                "density": density,
                "diameter": diameter,
                "maxDegree": max_degree,
                "maxDegreeIds": max_degree_ids,
                "numConnectedComponents": num_connected_components,
                "numEdges": num_edges,
                "size": size,
                "wikipediaLinkCount": wikipedia_link_count,
            }
        )
        if updated is not UNSET:
            field_dict["updated"] = updated
        if metrics_service is not UNSET:
            field_dict["metricsService"] = metrics_service

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.metrics_service import MetricsService
        from ..models.node_in_play_metrics import NodeInPlayMetrics

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        corpus = d.pop("corpus")

        nodes = []
        _nodes = d.pop("nodes")
        for nodes_item_data in _nodes:
            nodes_item = NodeInPlayMetrics.from_dict(nodes_item_data)

            nodes.append(nodes_item)

        average_clustering = d.pop("averageClustering")

        average_degree = d.pop("averageDegree")

        average_path_length = d.pop("averagePathLength")

        density = d.pop("density")

        diameter = d.pop("diameter")

        max_degree = d.pop("maxDegree")

        max_degree_ids = cast(list[str], d.pop("maxDegreeIds"))

        num_connected_components = d.pop("numConnectedComponents")

        num_edges = d.pop("numEdges")

        size = d.pop("size")

        def _parse_wikipedia_link_count(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        wikipedia_link_count = _parse_wikipedia_link_count(d.pop("wikipediaLinkCount"))

        _updated = d.pop("updated", UNSET)
        updated: datetime.datetime | Unset
        if isinstance(_updated, Unset):
            updated = UNSET
        else:
            updated = datetime.datetime.fromisoformat(_updated)

        _metrics_service = d.pop("metricsService", UNSET)
        metrics_service: MetricsService | Unset
        if isinstance(_metrics_service, Unset):
            metrics_service = UNSET
        else:
            metrics_service = MetricsService.from_dict(_metrics_service)

        play_metrics = cls(
            id=id,
            name=name,
            corpus=corpus,
            nodes=nodes,
            average_clustering=average_clustering,
            average_degree=average_degree,
            average_path_length=average_path_length,
            density=density,
            diameter=diameter,
            max_degree=max_degree,
            max_degree_ids=max_degree_ids,
            num_connected_components=num_connected_components,
            num_edges=num_edges,
            size=size,
            wikipedia_link_count=wikipedia_link_count,
            updated=updated,
            metrics_service=metrics_service,
        )

        play_metrics.additional_properties = d
        return play_metrics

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
