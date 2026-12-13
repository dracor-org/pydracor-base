from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PlayMetadata")


@_attrs_define
class PlayMetadata:
    """
    Attributes:
        id (str):
        name (str):
        title (str):
        subtitle (None | str):
        wikidata_id (None | str):
        first_author (str):
        year_normalized (int | None):
        year_written (None | str):
        year_premiered (None | str):
        year_printed (None | str):
        date_premiered (None | str):
        normalized_genre (None | str):
        libretto (bool):
        density (float):
        digital_source (None | str):
        original_source_number_of_pages (int | None):
        original_source_pub_place (None | str):
        original_source_publisher (None | str):
        original_source_year (int | None):
        average_clustering (float):
        average_degree (float):
        average_path_length (float):
        diameter (int):
        max_degree (int):
        max_degree_ids (str):
        num_of_l (int):
        num_connected_components (int):
        num_edges (int):
        num_of_acts (int):
        num_of_co_authors (int):
        num_of_p (int):
        num_of_person_groups (int):
        num_of_segments (int):
        num_of_speakers (int):
        num_of_speakers_male (int):
        num_of_speakers_female (int):
        num_of_speakers_unknown (int):
        size (int):
        wikipedia_link_count (int | None):
        word_count_sp (int):
        word_count_stage (int):
        word_count_text (int):
    """

    id: str
    name: str
    title: str
    subtitle: None | str
    wikidata_id: None | str
    first_author: str
    year_normalized: int | None
    year_written: None | str
    year_premiered: None | str
    year_printed: None | str
    date_premiered: None | str
    normalized_genre: None | str
    libretto: bool
    density: float
    digital_source: None | str
    original_source_number_of_pages: int | None
    original_source_pub_place: None | str
    original_source_publisher: None | str
    original_source_year: int | None
    average_clustering: float
    average_degree: float
    average_path_length: float
    diameter: int
    max_degree: int
    max_degree_ids: str
    num_of_l: int
    num_connected_components: int
    num_edges: int
    num_of_acts: int
    num_of_co_authors: int
    num_of_p: int
    num_of_person_groups: int
    num_of_segments: int
    num_of_speakers: int
    num_of_speakers_male: int
    num_of_speakers_female: int
    num_of_speakers_unknown: int
    size: int
    wikipedia_link_count: int | None
    word_count_sp: int
    word_count_stage: int
    word_count_text: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        title = self.title

        subtitle: None | str
        subtitle = self.subtitle

        wikidata_id: None | str
        wikidata_id = self.wikidata_id

        first_author = self.first_author

        year_normalized: int | None
        year_normalized = self.year_normalized

        year_written: None | str
        year_written = self.year_written

        year_premiered: None | str
        year_premiered = self.year_premiered

        year_printed: None | str
        year_printed = self.year_printed

        date_premiered: None | str
        date_premiered = self.date_premiered

        normalized_genre: None | str
        normalized_genre = self.normalized_genre

        libretto = self.libretto

        density = self.density

        digital_source: None | str
        digital_source = self.digital_source

        original_source_number_of_pages: int | None
        original_source_number_of_pages = self.original_source_number_of_pages

        original_source_pub_place: None | str
        original_source_pub_place = self.original_source_pub_place

        original_source_publisher: None | str
        original_source_publisher = self.original_source_publisher

        original_source_year: int | None
        original_source_year = self.original_source_year

        average_clustering = self.average_clustering

        average_degree = self.average_degree

        average_path_length = self.average_path_length

        diameter = self.diameter

        max_degree = self.max_degree

        max_degree_ids = self.max_degree_ids

        num_of_l = self.num_of_l

        num_connected_components = self.num_connected_components

        num_edges = self.num_edges

        num_of_acts = self.num_of_acts

        num_of_co_authors = self.num_of_co_authors

        num_of_p = self.num_of_p

        num_of_person_groups = self.num_of_person_groups

        num_of_segments = self.num_of_segments

        num_of_speakers = self.num_of_speakers

        num_of_speakers_male = self.num_of_speakers_male

        num_of_speakers_female = self.num_of_speakers_female

        num_of_speakers_unknown = self.num_of_speakers_unknown

        size = self.size

        wikipedia_link_count: int | None
        wikipedia_link_count = self.wikipedia_link_count

        word_count_sp = self.word_count_sp

        word_count_stage = self.word_count_stage

        word_count_text = self.word_count_text

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "title": title,
                "subtitle": subtitle,
                "wikidataId": wikidata_id,
                "firstAuthor": first_author,
                "yearNormalized": year_normalized,
                "yearWritten": year_written,
                "yearPremiered": year_premiered,
                "yearPrinted": year_printed,
                "datePremiered": date_premiered,
                "normalizedGenre": normalized_genre,
                "libretto": libretto,
                "density": density,
                "digitalSource": digital_source,
                "originalSourceNumberOfPages": original_source_number_of_pages,
                "originalSourcePubPlace": original_source_pub_place,
                "originalSourcePublisher": original_source_publisher,
                "originalSourceYear": original_source_year,
                "averageClustering": average_clustering,
                "averageDegree": average_degree,
                "averagePathLength": average_path_length,
                "diameter": diameter,
                "maxDegree": max_degree,
                "maxDegreeIds": max_degree_ids,
                "numOfL": num_of_l,
                "numConnectedComponents": num_connected_components,
                "numEdges": num_edges,
                "numOfActs": num_of_acts,
                "numOfCoAuthors": num_of_co_authors,
                "numOfP": num_of_p,
                "numOfPersonGroups": num_of_person_groups,
                "numOfSegments": num_of_segments,
                "numOfSpeakers": num_of_speakers,
                "numOfSpeakersMale": num_of_speakers_male,
                "numOfSpeakersFemale": num_of_speakers_female,
                "numOfSpeakersUnknown": num_of_speakers_unknown,
                "size": size,
                "wikipediaLinkCount": wikipedia_link_count,
                "wordCountSp": word_count_sp,
                "wordCountStage": word_count_stage,
                "wordCountText": word_count_text,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        title = d.pop("title")

        def _parse_subtitle(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        subtitle = _parse_subtitle(d.pop("subtitle"))

        def _parse_wikidata_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        wikidata_id = _parse_wikidata_id(d.pop("wikidataId"))

        first_author = d.pop("firstAuthor")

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

        def _parse_date_premiered(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        date_premiered = _parse_date_premiered(d.pop("datePremiered"))

        def _parse_normalized_genre(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        normalized_genre = _parse_normalized_genre(d.pop("normalizedGenre"))

        libretto = d.pop("libretto")

        density = d.pop("density")

        def _parse_digital_source(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        digital_source = _parse_digital_source(d.pop("digitalSource"))

        def _parse_original_source_number_of_pages(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        original_source_number_of_pages = _parse_original_source_number_of_pages(
            d.pop("originalSourceNumberOfPages")
        )

        def _parse_original_source_pub_place(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        original_source_pub_place = _parse_original_source_pub_place(
            d.pop("originalSourcePubPlace")
        )

        def _parse_original_source_publisher(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        original_source_publisher = _parse_original_source_publisher(
            d.pop("originalSourcePublisher")
        )

        def _parse_original_source_year(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        original_source_year = _parse_original_source_year(d.pop("originalSourceYear"))

        average_clustering = d.pop("averageClustering")

        average_degree = d.pop("averageDegree")

        average_path_length = d.pop("averagePathLength")

        diameter = d.pop("diameter")

        max_degree = d.pop("maxDegree")

        max_degree_ids = d.pop("maxDegreeIds")

        num_of_l = d.pop("numOfL")

        num_connected_components = d.pop("numConnectedComponents")

        num_edges = d.pop("numEdges")

        num_of_acts = d.pop("numOfActs")

        num_of_co_authors = d.pop("numOfCoAuthors")

        num_of_p = d.pop("numOfP")

        num_of_person_groups = d.pop("numOfPersonGroups")

        num_of_segments = d.pop("numOfSegments")

        num_of_speakers = d.pop("numOfSpeakers")

        num_of_speakers_male = d.pop("numOfSpeakersMale")

        num_of_speakers_female = d.pop("numOfSpeakersFemale")

        num_of_speakers_unknown = d.pop("numOfSpeakersUnknown")

        size = d.pop("size")

        def _parse_wikipedia_link_count(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        wikipedia_link_count = _parse_wikipedia_link_count(d.pop("wikipediaLinkCount"))

        word_count_sp = d.pop("wordCountSp")

        word_count_stage = d.pop("wordCountStage")

        word_count_text = d.pop("wordCountText")

        play_metadata = cls(
            id=id,
            name=name,
            title=title,
            subtitle=subtitle,
            wikidata_id=wikidata_id,
            first_author=first_author,
            year_normalized=year_normalized,
            year_written=year_written,
            year_premiered=year_premiered,
            year_printed=year_printed,
            date_premiered=date_premiered,
            normalized_genre=normalized_genre,
            libretto=libretto,
            density=density,
            digital_source=digital_source,
            original_source_number_of_pages=original_source_number_of_pages,
            original_source_pub_place=original_source_pub_place,
            original_source_publisher=original_source_publisher,
            original_source_year=original_source_year,
            average_clustering=average_clustering,
            average_degree=average_degree,
            average_path_length=average_path_length,
            diameter=diameter,
            max_degree=max_degree,
            max_degree_ids=max_degree_ids,
            num_of_l=num_of_l,
            num_connected_components=num_connected_components,
            num_edges=num_edges,
            num_of_acts=num_of_acts,
            num_of_co_authors=num_of_co_authors,
            num_of_p=num_of_p,
            num_of_person_groups=num_of_person_groups,
            num_of_segments=num_of_segments,
            num_of_speakers=num_of_speakers,
            num_of_speakers_male=num_of_speakers_male,
            num_of_speakers_female=num_of_speakers_female,
            num_of_speakers_unknown=num_of_speakers_unknown,
            size=size,
            wikipedia_link_count=wikipedia_link_count,
            word_count_sp=word_count_sp,
            word_count_stage=word_count_stage,
            word_count_text=word_count_text,
        )

        play_metadata.additional_properties = d
        return play_metadata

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
