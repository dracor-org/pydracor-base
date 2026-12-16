#!/usr/bin/env bash
#
# Regenerate the pydracor_base package from the OpenAPI specification of the
# DraCor API.
#
# Usage:
#   scripts/generate.sh <tag>          spec of a dracor-api release, e.g. 1.5.0
#   scripts/generate.sh --url <url>    spec served by a running DraCor instance
#
# The specification is saved as openapi.yaml. For a tag, info.version (which
# the API server normally fills in) is set to the tag.

set -euo pipefail

GENERATOR_VERSION=0.30.0

usage() {
  echo "Usage: $0 <dracor-api tag> | --url <spec URL>" >&2
  exit 1
}

root=$(cd "$(dirname "$0")/.." && pwd)
spec=$root/openapi.yaml
package=$root/pydracor_base

case ${1:-} in
  --url)
    [ $# -eq 2 ] || usage
    curl -fsS --compressed "$2" -o "$spec"
    ;;
  -*|"")
    usage
    ;;
  *)
    [ $# -eq 1 ] || usage
    tag=$1
    case $tag in
      *[!0-9A-Za-z.-]*)
        echo "Unexpected characters in tag: $tag" >&2
        exit 1
        ;;
    esac
    url=https://raw.githubusercontent.com/dracor-org/dracor-api/$tag/api.yaml
    curl -fsS "$url" -o "$spec"
    # replace the first "version:" line, which is info.version
    sed -i.bak "1,/^  version: /s/^  version: .*/  version: $tag/" "$spec"
    rm -f "$spec.bak"
    ;;
esac

echo "Generating from $(grep -m1 '^  version: ' "$spec")"

# Generate into a new directory and replace the package only on success
# (openapi-python-client --overwrite would keep files no longer generated).
tmp=$(mktemp -d "$root/.generate.XXXXXX")
trap 'rm -rf "$tmp"' EXIT
uvx "openapi-python-client==$GENERATOR_VERSION" generate \
  --path "$spec" \
  --config "$root/openapi-python-client.yaml" \
  --meta none \
  --output-path "$tmp/pydracor_base"
touch "$tmp/pydracor_base/py.typed"
rm -rf "$package"
mv "$tmp/pydracor_base" "$package"
