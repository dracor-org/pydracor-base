# pydracor-base

Python client for the [DraCor API](https://dracor.org/doc/api), generated
from its OpenAPI specification with
[openapi-python-client](https://github.com/openapi-generators/openapi-python-client).

Most users will want [pydracor](https://github.com/dracor-org/pydracor),
which builds on this package and offers a more convenient interface. Use
pydracor-base directly if you need endpoints that pydracor does not wrap, or
full control over the HTTP requests.

**API reference:** <https://dracor-org.github.io/pydracor-base/>

## Installation

```sh
pip install pydracor-base
```

Python 3.11 or later is required.

## Usage

Every API endpoint is a module in `pydracor_base.api.<tag>`, with four
functions: `sync` and `asyncio` return the parsed response, `sync_detailed`
and `asyncio_detailed` return a `Response` that also has the status code and
headers.

```python
from pydracor_base import Client
from pydracor_base.api.public import list_corpus_content, play_info, play_tei

client = Client(base_url="https://dracor.org/api/v1")

corpus = list_corpus_content.sync("ger", client=client)
print(corpus.title, len(corpus.plays))

play = play_info.sync("ger", "lessing-emilia-galotti", client=client)
print(play.title, [c.name for c in play.characters])

tei = play_tei.sync("ger", "lessing-emilia-galotti", client=client)  # str
```

Error responses documented in the API specification, such as 404 for an
unknown corpus, are not raised as exceptions. `sync` returns `None` for them,
or an error model where the specification defines one. Use `sync_detailed`
to check the status code:

```python
response = list_corpus_content.sync_detailed("no-such-corpus", client=client)
if response.status_code == 404:
    ...
```

Optional fields that are missing from a response have the value `UNSET`
(from `pydracor_base.types`) rather than `None`. `UNSET` is falsy, so
`if play.subtitle:` works as expected. Models can be converted to plain
dictionaries with `to_dict()`, which uses the JSON property names of the API.

Parameters with a fixed set of values take enum members, for example
`play_spoken_text.sync(..., sex=PlaySpokenTextSex.FEMALE)`.

## Versions

| pydracor-base | DraCor API | Generator |
| ------------- | ---------- | --------- |
| 2.0.0rc1      | 1.5.0-rc.3 | openapi-python-client 0.30.0 |
| 1.0.1         | 1.1.4      | openapi-generator 7.11.0 |

## Changes from 1.x

Version 2 is generated with openapi-python-client instead of
openapi-generator. Code using pydracor-base directly needs to be adapted:

- Endpoints are functions in modules (`play_info.sync(..., client=client)`)
  instead of methods of API classes (`PublicApi(api_client).play_info(...)`).
- `Client(base_url=...)` replaces `ApiClient` and `Configuration`.
- Models are [attrs](https://www.attrs.org) classes instead of pydantic
  models: use `to_dict()` / `from_dict()` instead of `model_dump()` /
  `model_validate()`.
- Documented error responses are returned instead of raised (see above).
- Missing optional fields are `UNSET` instead of `None`.
- `pydracor_base.__version__` is gone; use
  `importlib.metadata.version("pydracor-base")`.
- Python 3.11 or later is required.

## Regenerating the client

The package is regenerated with [uv](https://docs.astral.sh/uv/) from the
specification of a dracor-api release:

```sh
scripts/generate.sh 1.5.0
```

This saves the specification as `openapi.yaml` and replaces the
`pydracor_base` directory. Generator settings are in
`openapi-python-client.yaml`. `scripts/generate.sh --url <URL>` generates
from the specification served by a running DraCor instance instead.

When dracor-api publishes a release, the workflow
`.github/workflows/regenerate.yml` runs the script and opens a pull request.
After review, set the package version in `pyproject.toml`, update the table
above, merge, and publish:

```sh
uv build
uv publish
```

## Tests

The smoke tests need a DraCor API with the
[test corpus](https://github.com/dracor-org/testdracor) loaded. They run
against the DraCor staging server by default:

```sh
uv run pytest
DRACOR_API_BASE=http://localhost:8081/exist/restxq/v1 uv run pytest
```

In CI, the workflow "API tests" builds the API from the dracor-api release
that `openapi.yaml` was generated from and loads the test corpus, using the
test setup of dracor-api:

```sh
git clone https://github.com/dracor-org/dracor-api.git
cd dracor-api
git checkout 1.5.0-rc.3
docker compose -f compose.yml -f compose.t.yml up --detach --wait
```

It runs for changes to the package, the specification or the tests. To test
against staging instead, run the workflow by hand with "api: staging".

## License

MIT, see [LICENSE](LICENSE).
