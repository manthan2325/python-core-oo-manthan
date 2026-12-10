#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
scratch=$(mktemp -d)
trap 'rm -rf -- "$scratch"' EXIT

# Audit the old pin as metadata only. The vulnerable version is never installed.
if pip-audit --no-deps -r requirements-before.txt -f json -o "$scratch/before.json"; then
    echo "Expected the historical pin to have advisories" >&2
    exit 1
fi
python - "$scratch/before.json" <<'PY'
import json
import sys
from pathlib import Path

report = json.loads(Path(sys.argv[1]).read_text())
assert any(item["vulns"] for item in report["dependencies"])
print("Historical pin has known advisories.")
PY
pip-audit --no-deps --require-hashes -r requirements.lock
python -m venv "$scratch/.venv"
"$scratch/.venv/bin/python" -m pip install --require-hashes -r requirements.lock
"$scratch/.venv/bin/python" -m pip check
