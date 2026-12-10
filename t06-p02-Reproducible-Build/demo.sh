#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
scratch=$(mktemp -d)
trap 'rm -rf -- "$scratch"' EXIT

python -m venv "$scratch/original"
python -m venv "$scratch/rebuilt"
original="$scratch/original/bin/python"
rebuilt="$scratch/rebuilt/bin/python"
"$original" -m pip install requests
"$original" -m pip freeze > "$scratch/requirements.txt"
"$rebuilt" -m pip install -r "$scratch/requirements.txt"
"$rebuilt" -m pip freeze > "$scratch/rebuilt.txt"
diff -u "$scratch/requirements.txt" "$scratch/rebuilt.txt"
echo "Installed dependency versions match."
