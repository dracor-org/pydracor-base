"""Contains all the data models used in inputs/outputs"""

from .author import Author
from .character import Character
from .character_in_play_metadata import CharacterInPlayMetadata
from .character_in_play_metadata_sex_type_1 import CharacterInPlayMetadataSexType1
from .character_in_play_metadata_sex_type_2_type_1 import (
    CharacterInPlayMetadataSexType2Type1,
)
from .character_in_play_metadata_sex_type_3_type_1 import (
    CharacterInPlayMetadataSexType3Type1,
)
from .character_sex_type_1 import CharacterSexType1
from .character_sex_type_2_type_1 import CharacterSexType2Type1
from .character_sex_type_3_type_1 import CharacterSexType3Type1
from .corpus import Corpus
from .corpus_in_corpora import CorpusInCorpora
from .corpus_metrics import CorpusMetrics
from .dts_citable_unit import DtsCitableUnit
from .dts_citable_unit_dublin_core import DtsCitableUnitDublinCore
from .dts_citable_unit_extensions import DtsCitableUnitExtensions
from .dts_citable_unit_type import DtsCitableUnitType
from .dts_collection import DtsCollection
from .dts_collection_dts_version import DtsCollectionDtsVersion
from .dts_collection_member import DtsCollectionMember
from .dts_collection_member_citation_trees_item import (
    DtsCollectionMemberCitationTreesItem,
)
from .dts_collection_member_dublin_core import DtsCollectionMemberDublinCore
from .dts_collection_member_extensions import DtsCollectionMemberExtensions
from .dts_collection_member_type import DtsCollectionMemberType
from .dts_entrypoint import DtsEntrypoint
from .dts_entrypoint_dts_version import DtsEntrypointDtsVersion
from .dts_entrypoint_type import DtsEntrypointType
from .dts_navigation import DtsNavigation
from .dts_navigation_dts_version import DtsNavigationDtsVersion
from .dts_navigation_type import DtsNavigationType
from .external_reference_resource_id import ExternalReferenceResourceId
from .get_dts_collection_nav import GetDtsCollectionNav
from .get_dts_document_media_type import GetDtsDocumentMediaType
from .github_webhook_body import GithubWebhookBody
from .github_webhook_response_200 import GithubWebhookResponse200
from .github_webhook_x_git_hub_event import GithubWebhookXGitHubEvent
from .info import Info
from .info_status import InfoStatus
from .list_corpora_include import ListCorporaInclude
from .load_corpus_response_202 import LoadCorpusResponse202
from .metrics_service import MetricsService
from .node_in_play_metrics import NodeInPlayMetrics
from .oai_pmh_metadata_prefix import OaiPmhMetadataPrefix
from .oai_pmh_post_body import OaiPmhPostBody
from .oai_pmh_verb import OaiPmhVerb
from .play import Play
from .play_in_corpus import PlayInCorpus
from .play_metadata import PlayMetadata
from .play_metrics import PlayMetrics
from .play_spoken_text_sex import PlaySpokenTextSex
from .play_with_wikidata_character import PlayWithWikidataCharacter
from .post_corpora_json_body import PostCorporaJsonBody
from .post_corpora_response_200 import PostCorporaResponse200
from .relation_item_in_play_metadata import RelationItemInPlayMetadata
from .relation_item_in_play_metadata_type import RelationItemInPlayMetadataType
from .segment_item_in_play_metadata import SegmentItemInPlayMetadata
from .source_in_play_metadata import SourceInPlayMetadata
from .spoken_text_by_character import SpokenTextByCharacter
from .spoken_text_by_character_sex_type_1 import SpokenTextByCharacterSexType1
from .spoken_text_by_character_sex_type_2_type_1 import (
    SpokenTextByCharacterSexType2Type1,
)
from .spoken_text_by_character_sex_type_3_type_1 import (
    SpokenTextByCharacterSexType3Type1,
)
from .update_status import UpdateStatus
from .wikidata_author_info_response_200 import WikidataAuthorInfoResponse200
from .wikidata_author_info_response_404 import WikidataAuthorInfoResponse404
from .wikidata_character_with_plays import WikidataCharacterWithPlays
from .word_counts import WordCounts

__all__ = (
    "Author",
    "Character",
    "CharacterInPlayMetadata",
    "CharacterInPlayMetadataSexType1",
    "CharacterInPlayMetadataSexType2Type1",
    "CharacterInPlayMetadataSexType3Type1",
    "CharacterSexType1",
    "CharacterSexType2Type1",
    "CharacterSexType3Type1",
    "Corpus",
    "CorpusInCorpora",
    "CorpusMetrics",
    "DtsCitableUnit",
    "DtsCitableUnitDublinCore",
    "DtsCitableUnitExtensions",
    "DtsCitableUnitType",
    "DtsCollection",
    "DtsCollectionDtsVersion",
    "DtsCollectionMember",
    "DtsCollectionMemberCitationTreesItem",
    "DtsCollectionMemberDublinCore",
    "DtsCollectionMemberExtensions",
    "DtsCollectionMemberType",
    "DtsEntrypoint",
    "DtsEntrypointDtsVersion",
    "DtsEntrypointType",
    "DtsNavigation",
    "DtsNavigationDtsVersion",
    "DtsNavigationType",
    "ExternalReferenceResourceId",
    "GetDtsCollectionNav",
    "GetDtsDocumentMediaType",
    "GithubWebhookBody",
    "GithubWebhookResponse200",
    "GithubWebhookXGitHubEvent",
    "Info",
    "InfoStatus",
    "ListCorporaInclude",
    "LoadCorpusResponse202",
    "MetricsService",
    "NodeInPlayMetrics",
    "OaiPmhMetadataPrefix",
    "OaiPmhPostBody",
    "OaiPmhVerb",
    "Play",
    "PlayInCorpus",
    "PlayMetadata",
    "PlayMetrics",
    "PlaySpokenTextSex",
    "PlayWithWikidataCharacter",
    "PostCorporaJsonBody",
    "PostCorporaResponse200",
    "RelationItemInPlayMetadata",
    "RelationItemInPlayMetadataType",
    "SegmentItemInPlayMetadata",
    "SourceInPlayMetadata",
    "SpokenTextByCharacter",
    "SpokenTextByCharacterSexType1",
    "SpokenTextByCharacterSexType2Type1",
    "SpokenTextByCharacterSexType3Type1",
    "UpdateStatus",
    "WikidataAuthorInfoResponse200",
    "WikidataAuthorInfoResponse404",
    "WikidataCharacterWithPlays",
    "WordCounts",
)
