from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.author import Author
    from ..models.character_in_play_metadata import CharacterInPlayMetadata
    from ..models.relation_item_in_play_metadata import RelationItemInPlayMetadata
    from ..models.segment_item_in_play_metadata import SegmentItemInPlayMetadata
    from ..models.source_in_play_metadata import SourceInPlayMetadata


T = TypeVar("T", bound="Play")


@_attrs_define
class Play:
    """
    Attributes:
        id (str):
        uri (str):
        name (str):
        corpus (str):
        title (str):
        authors (list[Author]):
        year_normalized (int | None):
        year_written (None | str):
        year_premiered (None | str):
        year_printed (None | str):
        normalized_genre (None | str):
        libretto (bool):
        all_in_index (float | None):
        all_in_segment (int | None):
        characters (list[CharacterInPlayMetadata]):
        segments (list[SegmentItemInPlayMetadata]):
        subtitle (None | str | Unset):
        title_en (str | Unset):
        subtitle_en (str | Unset):
        commit (str | Unset):
        editors (list[Author] | Unset):
        date_premiered (str | Unset):
        relations (list[RelationItemInPlayMetadata] | Unset):
        source (SourceInPlayMetadata | Unset):
        original_source (str | Unset):
        wikidata_id (None | str | Unset):
    """

    id: str
    uri: str
    name: str
    corpus: str
    title: str
    authors: list[Author]
    year_normalized: int | None
    year_written: None | str
    year_premiered: None | str
    year_printed: None | str
    normalized_genre: None | str
    libretto: bool
    all_in_index: float | None
    all_in_segment: int | None
    characters: list[CharacterInPlayMetadata]
    segments: list[SegmentItemInPlayMetadata]
    subtitle: None | str | Unset = UNSET
    title_en: str | Unset = UNSET
    subtitle_en: str | Unset = UNSET
    commit: str | Unset = UNSET
    editors: list[Author] | Unset = UNSET
    date_premiered: str | Unset = UNSET
    relations: list[RelationItemInPlayMetadata] | Unset = UNSET
    source: SourceInPlayMetadata | Unset = UNSET
    original_source: str | Unset = UNSET
    wikidata_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        uri = self.uri

        name = self.name

        corpus = self.corpus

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

        normalized_genre: None | str
        normalized_genre = self.normalized_genre

        libretto = self.libretto

        all_in_index: float | None
        all_in_index = self.all_in_index

        all_in_segment: int | None
        all_in_segment = self.all_in_segment

        characters = []
        for characters_item_data in self.characters:
            characters_item = characters_item_data.to_dict()
            characters.append(characters_item)

        segments = []
        for segments_item_data in self.segments:
            segments_item = segments_item_data.to_dict()
            segments.append(segments_item)

        subtitle: None | str | Unset
        if isinstance(self.subtitle, Unset):
            subtitle = UNSET
        else:
            subtitle = self.subtitle

        title_en = self.title_en

        subtitle_en = self.subtitle_en

        commit = self.commit

        editors: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.editors, Unset):
            editors = []
            for editors_item_data in self.editors:
                editors_item = editors_item_data.to_dict()
                editors.append(editors_item)

        date_premiered = self.date_premiered

        relations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.relations, Unset):
            relations = []
            for relations_item_data in self.relations:
                relations_item = relations_item_data.to_dict()
                relations.append(relations_item)

        source: dict[str, Any] | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source.to_dict()

        original_source = self.original_source

        wikidata_id: None | str | Unset
        if isinstance(self.wikidata_id, Unset):
            wikidata_id = UNSET
        else:
            wikidata_id = self.wikidata_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "uri": uri,
                "name": name,
                "corpus": corpus,
                "title": title,
                "authors": authors,
                "yearNormalized": year_normalized,
                "yearWritten": year_written,
                "yearPremiered": year_premiered,
                "yearPrinted": year_printed,
                "normalizedGenre": normalized_genre,
                "libretto": libretto,
                "allInIndex": all_in_index,
                "allInSegment": all_in_segment,
                "characters": characters,
                "segments": segments,
            }
        )
        if subtitle is not UNSET:
            field_dict["subtitle"] = subtitle
        if title_en is not UNSET:
            field_dict["titleEn"] = title_en
        if subtitle_en is not UNSET:
            field_dict["subtitleEn"] = subtitle_en
        if commit is not UNSET:
            field_dict["commit"] = commit
        if editors is not UNSET:
            field_dict["editors"] = editors
        if date_premiered is not UNSET:
            field_dict["datePremiered"] = date_premiered
        if relations is not UNSET:
            field_dict["relations"] = relations
        if source is not UNSET:
            field_dict["source"] = source
        if original_source is not UNSET:
            field_dict["originalSource"] = original_source
        if wikidata_id is not UNSET:
            field_dict["wikidataId"] = wikidata_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.author import Author
        from ..models.character_in_play_metadata import CharacterInPlayMetadata
        from ..models.relation_item_in_play_metadata import RelationItemInPlayMetadata
        from ..models.segment_item_in_play_metadata import SegmentItemInPlayMetadata
        from ..models.source_in_play_metadata import SourceInPlayMetadata

        d = dict(src_dict)
        id = d.pop("id")

        uri = d.pop("uri")

        name = d.pop("name")

        corpus = d.pop("corpus")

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

        def _parse_normalized_genre(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        normalized_genre = _parse_normalized_genre(d.pop("normalizedGenre"))

        libretto = d.pop("libretto")

        def _parse_all_in_index(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        all_in_index = _parse_all_in_index(d.pop("allInIndex"))

        def _parse_all_in_segment(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        all_in_segment = _parse_all_in_segment(d.pop("allInSegment"))

        characters = []
        _characters = d.pop("characters")
        for characters_item_data in _characters:
            characters_item = CharacterInPlayMetadata.from_dict(characters_item_data)

            characters.append(characters_item)

        segments = []
        _segments = d.pop("segments")
        for segments_item_data in _segments:
            segments_item = SegmentItemInPlayMetadata.from_dict(segments_item_data)

            segments.append(segments_item)

        def _parse_subtitle(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        subtitle = _parse_subtitle(d.pop("subtitle", UNSET))

        title_en = d.pop("titleEn", UNSET)

        subtitle_en = d.pop("subtitleEn", UNSET)

        commit = d.pop("commit", UNSET)

        _editors = d.pop("editors", UNSET)
        editors: list[Author] | Unset = UNSET
        if _editors is not UNSET:
            editors = []
            for editors_item_data in _editors:
                editors_item = Author.from_dict(editors_item_data)

                editors.append(editors_item)

        date_premiered = d.pop("datePremiered", UNSET)

        _relations = d.pop("relations", UNSET)
        relations: list[RelationItemInPlayMetadata] | Unset = UNSET
        if _relations is not UNSET:
            relations = []
            for relations_item_data in _relations:
                relations_item = RelationItemInPlayMetadata.from_dict(
                    relations_item_data
                )

                relations.append(relations_item)

        _source = d.pop("source", UNSET)
        source: SourceInPlayMetadata | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = SourceInPlayMetadata.from_dict(_source)

        original_source = d.pop("originalSource", UNSET)

        def _parse_wikidata_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        wikidata_id = _parse_wikidata_id(d.pop("wikidataId", UNSET))

        play = cls(
            id=id,
            uri=uri,
            name=name,
            corpus=corpus,
            title=title,
            authors=authors,
            year_normalized=year_normalized,
            year_written=year_written,
            year_premiered=year_premiered,
            year_printed=year_printed,
            normalized_genre=normalized_genre,
            libretto=libretto,
            all_in_index=all_in_index,
            all_in_segment=all_in_segment,
            characters=characters,
            segments=segments,
            subtitle=subtitle,
            title_en=title_en,
            subtitle_en=subtitle_en,
            commit=commit,
            editors=editors,
            date_premiered=date_premiered,
            relations=relations,
            source=source,
            original_source=original_source,
            wikidata_id=wikidata_id,
        )

        play.additional_properties = d
        return play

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
