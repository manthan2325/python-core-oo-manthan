#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
scratch=$(mktemp -d)
trap 'rm -rf -- "$scratch"' EXIT

python -m venv "$scratch/.venv"
source "$scratch/.venv/bin/activate"
python -m pip install requests
python -c 'import sys; assert sys.prefix != sys.base_prefix; print(sys.executable)'
python -m pip list
