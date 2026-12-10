#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
scratch=$(mktemp -d)
trap 'rm -rf -- "$scratch"' EXIT

cp -R pyproject.toml src "$scratch"
cd -- "$scratch"
python -m venv "$scratch/runtime"
python -m venv "$scratch/dev"
"$scratch/runtime/bin/python" -m pip install .
"$scratch/dev/bin/python" -m pip install '.[dev]'
"$scratch/runtime/bin/python" -c 'from importlib.util import find_spec; assert find_spec("requests"); assert not find_spec("pytest"); print("Runtime: requests only")'
"$scratch/dev/bin/python" -c 'from importlib.util import find_spec; assert all(find_spec(name) for name in ("requests", "pytest", "ruff", "mypy")); print("Development: requests plus pytest, ruff, and mypy")'
