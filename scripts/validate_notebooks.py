#!/usr/bin/env python3
"""Validate notebook structure, archive guards, and secret/API hygiene."""

from __future__ import annotations

import ast
import re
import sys
from pathlib import Path

import nbformat

ROOT = Path(__file__).resolve().parents[1]
ARCHIVED = {
    "make_data_count_2025_legacy.ipynb",
    "melting_point_exploration_legacy.ipynb",
}
SYNTHETIC = {"ariel_data_challenge_2025_synthetic_demo.ipynb"}
ACTIVE_PYTHON = {
    "make_data_count_2025_hardened.ipynb",
    "melting_point_hardened_baseline.ipynb",
    "ms_strange_geospatial_screening_hardened.ipynb",
    "python/A.30-Animation-in-Jupyter-Notebooks.ipynb",
}
LEGACY_API = re.compile(
    r"openai\.ChatCompletion|openai\.api_key|YOUR_OPENAI_API_KEY", re.I
)
HARDCODED_SECRET = re.compile(
    r"""(?i)(?:api[_-]?key|client[_-]?secret|password)\s*=\s*['"][^'"]{12,}['"]"""
)


def source_text(cell) -> str:
    source = cell.get("source", "")
    return "".join(source) if isinstance(source, list) else str(source)


def main() -> int:
    failures: list[str] = []
    notebooks = sorted(ROOT.rglob("*.ipynb"))
    if not notebooks:
        failures.append("No notebooks found.")

    for path in notebooks:
        relative = path.relative_to(ROOT).as_posix()
        try:
            notebook = nbformat.read(path, as_version=4)
            nbformat.validate(notebook)
        except Exception as exc:
            failures.append(f"{relative}: invalid notebook: {exc}")
            continue

        code_cells = [cell for cell in notebook.cells if cell.cell_type == "code"]
        if path.name in ARCHIVED:
            first_code = next(
                (cell for cell in notebook.cells if cell.cell_type == "code"), None
            )
            if first_code is None or "ARCHIVED NOTEBOOK" not in source_text(first_code):
                failures.append(
                    f"{relative}: archived notebook is missing its Run-All guard."
                )
        if path.name in SYNTHETIC:
            first_md = next(
                (cell for cell in notebook.cells if cell.cell_type == "markdown"), None
            )
            if first_md is None or "SYNTHETIC DEMO ONLY" not in source_text(first_md):
                failures.append(f"{relative}: synthetic demo warning is missing.")

        for index, cell in enumerate(code_cells):
            source = source_text(cell)
            if cell.execution_count is not None or cell.outputs:
                failures.append(
                    f"{relative} code cell {index}: stale outputs/execution count must be cleared."
                )
            if LEGACY_API.search(source):
                failures.append(
                    f"{relative} code cell {index}: legacy OpenAI API/key pattern remains."
                )
            if HARDCODED_SECRET.search(source):
                failures.append(
                    f"{relative} code cell {index}: possible hardcoded secret."
                )
            if relative in ACTIVE_PYTHON:
                if source.lstrip().startswith(("!", "%")):
                    failures.append(
                        f"{relative} code cell {index}: shell/IPython magic is not allowed in active notebooks."
                    )
                else:
                    try:
                        ast.parse(source)
                    except SyntaxError as exc:
                        failures.append(
                            f"{relative} code cell {index}: Python syntax error: {exc}"
                        )

    if failures:
        print("\n".join(failures), file=sys.stderr)
        return 1
    print(
        f"Validated {len(notebooks)} notebook files; outputs are cleared and safety guards are present."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
