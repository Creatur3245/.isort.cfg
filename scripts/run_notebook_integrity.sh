#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

echo "== Notebook structure, policy, and Python syntax =="
python scripts/validate_notebooks.py

echo "== Repository pre-commit hooks =="
pre-commit run --all-files

echo "== Python helper lint and bytecode compilation =="
ruff check scripts/validate_notebooks.py
ruff format --check scripts/validate_notebooks.py
python -m compileall -q scripts/validate_notebooks.py

echo "== Bash syntax validation =="
shell_count=0
while IFS= read -r -d '' script_path; do
  bash -n "$script_path"
  printf 'bash -n OK: %s\n' "$script_path"
  shell_count=$((shell_count + 1))
done < <(find . -type f -name '*.sh' -not -path './.git/*' -print0)

printf 'Validated %s shell scripts.\n' "$shell_count"

echo "== Whitespace / patch hygiene =="
git diff --check

echo "Notebook integrity gates completed. This is static validation, not clean-kernel notebook execution or official contest evaluation."
