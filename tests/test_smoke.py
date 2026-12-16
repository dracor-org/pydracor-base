"""Smoke tests against a running DraCor API.

The API base defaults to the staging server and can be set with the
environment variable DRACOR_API_BASE.
"""

import os

import pytest

from pydracor_base import Client
from pydracor_base.api.dts import get_dts_document
from pydracor_base.api.public import (
    corpus_metadata_csv_endpoint,
    list_corpora,
    list_corpus_content,
    network_csv,
    network_gexf,
    play_info,
    play_tei,
)
from pydracor_base.models import CorpusInCorpora, Play

API_BASE = os.environ.get("DRACOR_API_BASE", "https://staging.dracor.org/api/v1")
CORPUS = "ger"
PLAY = "lessing-emilia-galotti"


@pytest.fixture(scope="module")
def client():
    with Client(base_url=API_BASE, timeout=60) as client:
        yield client


def test_list_corpora(client):
    corpora = list_corpora.sync(client=client)
    assert isinstance(corpora, list)
    assert all(isinstance(corpus, CorpusInCorpora) for corpus in corpora)
    assert CORPUS in [corpus.name for corpus in corpora]


def test_play_info(client):
    play = play_info.sync(CORPUS, PLAY, client=client)
    assert isinstance(play, Play)
    assert play.name == PLAY
    assert play.characters


def test_unknown_corpus_returns_404(client):
    response = list_corpus_content.sync_detailed("no-such-corpus", client=client)
    assert response.status_code == 404


# The following endpoints only work because openapi-python-client.yaml maps
# their content types to text/plain.


def test_play_tei_is_text(client):
    tei = play_tei.sync(CORPUS, PLAY, client=client)
    assert isinstance(tei, str)
    assert "<TEI" in tei


def test_network_gexf_is_text(client):
    gexf = network_gexf.sync(CORPUS, PLAY, client=client)
    assert isinstance(gexf, str)
    assert "<gexf" in gexf


def test_network_csv_is_text(client):
    csv = network_csv.sync(CORPUS, PLAY, client=client)
    assert isinstance(csv, str)
    assert csv.startswith("Source,")


def test_corpus_metadata_csv_is_text(client):
    # A small corpus, since an uncached metadata CSV for CORPUS takes about
    # a minute to compute.
    csv = corpus_metadata_csv_endpoint.sync("als", client=client)
    assert isinstance(csv, str)
    assert csv.startswith("name,id,")


def test_dts_document_is_text(client):
    play = play_info.sync(CORPUS, PLAY, client=client)
    resource = API_BASE.removesuffix("/api/v1") + "/id/" + play.id
    document = get_dts_document.sync(client=client, resource=resource)
    assert isinstance(document, str)
    assert "<TEI" in document
