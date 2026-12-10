#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
scratch=$(mktemp -d)
trap 'rm -rf -- "$scratch"' EXIT

cp -R constraints.txt legacy-sdk legacy-sdk-upgraded modern-sdk "$scratch"
cd -- "$scratch"
python -m venv "$scratch/.venv"
python="$scratch/.venv/bin/python"
# Install separately so pip allows replacing the shared dependency.
"$python" -m pip install ./modern-sdk
"$python" -m pip install ./legacy-sdk
if "$python" -m pip check > "$scratch/check.log"; then
    echo "Expected an incompatible environment" >&2
    exit 1
fi
cat "$scratch/check.log"
grep -F 'modern-sdk' "$scratch/check.log"
"$python" -m pip install --upgrade -c constraints.txt ./legacy-sdk-upgraded ./modern-sdk
"$python" -m pip check
