from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.author import Author
    from ..models.source_in_play_metadata import SourceInPlayMetadata


T = TypeVar("T", bound="PlayInCorpus")


@_attrs_define
class PlayInCorpus:
    """
    Attributes:
        id (str):
        uri (str):
        name (str):
        title (str):
        authors (list[Author]):
        year_normalized (int | None):
        year_written (None | str):
        year_premiered (None | str):
        year_printed (None | str):
        networkdata_csv_url (str):
        network_size (int):
        wikidata_id (None | str):
        subtitle (str | Unset):
        title_en (str | Unset):
        subtitle_en (str | Unset):
        editors (list[Author] | Unset):
        date_premiered (str | Unset):
        source (SourceInPlayMetadata | Unset):
    """

    id: str
    uri: str
    name: str
    title: str
    authors: list[Author]
    year_normalized: int | None
    year_written: None | str
    year_premiered: None | str
    year_printed: None | str
    networkdata_csv_url: str
    network_size: int
    wikidata_id: None | str
    subtitle: str | Unset = UNSET
    title_en: str | Unset = UNSET
    subtitle_en: str | Unset = UNSET
    editors: list[Author] | Unset = UNSET
    date_premiered: str | Unset = UNSET
    source: SourceInPlayMetadata | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        uri = self.uri

        name = self.name

        title = self.title

        authors = []
        for authors_item_data in self.authors:
            authors_item = authors_item_data.to_dict()
            authors.append(authors_item)

        year_normalized: int | None
        year_normalized = self.year_normalized

        year_written: None | str
        year_written = self.year_written

        year_premiered: None | str
        year_premiered = self.year_premiered

        year_printed: None | str
        year_printed = self.year_printed

        networkdata_csv_url = self.networkdata_csv_url

        network_size = self.network_size

        wikidata_id: None | str
        wikidata_id = self.wikidata_id

        subtitle = self.subtitle

        title_en = self.title_en

        subtitle_en = self.subtitle_en

        editors: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.editors, Unset):
            editors = []
            for editors_item_data in self.editors:
                editors_item = editors_item_data.to_dict()
                editors.append(editors_item)

        date_premiered = self.date_premiered

        source: dict[str, Any] | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "uri": uri,
                "name": name,
                "title": title,
                "authors": authors,
                "yearNormalized": year_normalized,
                "yearWritten": year_written,
                "yearPremiered": year_premiered,
                "yearPrinted": year_printed,
                "networkdataCsvUrl": networkdata_csv_url,
                "networkSize": network_size,
                "wikidataId": wikidata_id,
            }
        )
        if subtitle is not UNSET:
            field_dict["subtitle"] = subtitle
        if title_en is not UNSET:
            field_dict["titleEn"] = title_en
        if subtitle_en is not UNSET:
            field_dict["subtitleEn"] = subtitle_en
        if editors is not UNSET:
            field_dict["editors"] = editors
        if date_premiered is not UNSET:
            field_dict["datePremiered"] = date_premiered
        if source is not UNSET:
            field_dict["source"] = source

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.author import Author
        from ..models.source_in_play_metadata import SourceInPlayMetadata

        d = dict(src_dict)
        id = d.pop("id")

        uri = d.pop("uri")

        name = d.pop("name")

        title = d.pop("title")

        authors = []
        _authors = d.pop("authors")
        for authors_item_data in _authors:
            authors_item = Author.from_dict(authors_item_data)

            authors.append(authors_item)

        def _parse_year_normalized(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        year_normalized = _parse_year_normalized(d.pop("yearNormalized"))

        def _parse_year_written(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        year_written = _parse_year_written(d.pop("yearWritten"))

        def _parse_year_premiered(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        year_premiered = _parse_year_premiered(d.pop("yearPremiered"))

        def _parse_year_printed(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        year_printed = _parse_year_printed(d.pop("yearPrinted"))

        networkdata_csv_url = d.pop("networkdataCsvUrl")

        network_size = d.pop("networkSize")

        def _parse_wikidata_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        wikidata_id = _parse_wikidata_id(d.pop("wikidataId"))

        subtitle = d.pop("subtitle", UNSET)

        title_en = d.pop("titleEn", UNSET)

        subtitle_en = d.pop("subtitleEn", UNSET)

        _editors = d.pop("editors", UNSET)
        editors: list[Author] | Unset = UNSET
        if _editors is not UNSET:
            editors = []
            for editors_item_data in _editors:
                editors_item = Author.from_dict(editors_item_data)

                editors.append(editors_item)

        date_premiered = d.pop("datePremiered", UNSET)

        _source = d.pop("source", UNSET)
        source: SourceInPlayMetadata | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = SourceInPlayMetadata.from_dict(_source)

        play_in_corpus = cls(
            id=id,
            uri=uri,
            name=name,
            title=title,
            authors=authors,
            year_normalized=year_normalized,
            year_written=year_written,
            year_premiered=year_premiered,
            year_printed=year_printed,
            networkdata_csv_url=networkdata_csv_url,
            network_size=network_size,
            wikidata_id=wikidata_id,
            subtitle=subtitle,
            title_en=title_en,
            subtitle_en=subtitle_en,
            editors=editors,
            date_premiered=date_premiered,
            source=source,
        )

        play_in_corpus.additional_properties = d
        return play_in_corpus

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
