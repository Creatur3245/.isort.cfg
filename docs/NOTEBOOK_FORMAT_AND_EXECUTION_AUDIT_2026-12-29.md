# Notebook format and execution audit — 2026-12-29

**Repository:** `.isort.cfg`
**PR:** [#2 — Notebook integrity](https://github.com/Creatur3245/.isort.cfg/pull/2)
**Reviewed head:** `258503141f06cab754c82f2fe9f4b0a42b8419ec`
**Scope:** all six `.ipynb` files in the reviewed PR tree. This is a source-format audit, not a clean-kernel run or competition certification.

## 1. Notebook inventory and source formatting

All six notebooks parsed as nbformat 4.5. No invalid cell types, trailing whitespace in cell source, saved outputs, or stale execution counts were found. Empty source lines are counted as normal formatting, not automatically treated as defects. Long lines are reported, not automatically rewritten, because Markdown, URLs, generated code, and legacy examples may have different policies.

| Notebook | Cells | Code | Blank cells | Empty source lines | Source lines >120 chars | Code cells with magics |
|---|---:|---:|---:|---:|---:|---:|
| `ariel_data_challenge_2025_synthetic_demo.ipynb` | 2 | 1 | 0 | 11 | 1 | 0 |
| `make_data_count_2025_hardened.ipynb` | 15 | 7 | 0 | 56 | 9 | 0 |
| `make_data_count_2025_legacy.ipynb` | 233 | 106 | 1 | 638 | 160 | 2 |
| `melting_point_exploration_legacy.ipynb` | 166 | 89 | 0 | 374 | 122 | 3 |
| `melting_point_hardened_baseline.ipynb` | 10 | 5 | 0 | 35 | 5 | 0 |
| `python/A.30-Animation-in-Jupyter-Notebooks.ipynb` | 8 | 3 | 0 | 16 | 4 | 0 |
| **Total** | **434** | **211** | **1** | **1,130** | **301** | **5** |

### Interpretation

- The one blank cell is Markdown cell 4 in the archived Make Data Count notebook. It is retained in a legacy/archived artifact; no historical cell was removed in this audit.
- The two archived/legacy notebooks account for 282 cells and 282 of the 301 long source lines. Their contents should not be silently reformatted or presented as the active pipeline.
- The hardened Make Data Count and melting-point notebooks have 14 long source lines combined. Review these individually for readability and reproducibility; do not change long URLs, mathematical expressions, or schema examples without reason.
- The five code cells containing IPython/shell magic are in legacy notebooks. They are not in the active-Python AST validation set. They need a matching kernel/language-aware review if those archives are ever reactivated.
- All six notebooks have zero saved outputs and null execution counts in the inspected source. This is clean-output hygiene, not evidence that any notebook was executed.

## 2. Notebook role and acceptance status

| Notebook | Role | Current disposition | Acceptance still required |
|---|---|---|---|
| Ariel synthetic demo | Synthetic-only NumPy/Pandas/Matplotlib demonstration | Static JSON/AST and warning checks pass in the notebook integrity workflow. | No mission-data inference. Keep synthetic disclaimer; do not claim sensor calibration or real mission results. |
| Make Data Count hardened | Current candidate for hardened extraction workflow | Static checks only; no official corpus run verified. | Official train/sample/evaluator, PDF/XML parser tests, DOI/accession extraction, article-grouped validation, exact output schema, clean online/offline execution. |
| Make Data Count legacy | Archived reference only | Archive guard required; not a production submission candidate. | Keep fenced from default Run-All; if revived, compare behavior to official evaluator and document all legacy magics/dependencies. |
| Melting Point legacy | Archived exploration | Archive guard required; not a production submission candidate. | Do not use as baseline until official data, target units, split, dependencies, and evaluation are re-established. |
| Melting Point hardened baseline | Candidate hardened baseline | Static checks only; no official-data model reproduction verified. | Official data/sample, target units, scaffold split, RDKit lock, OOF MAE, external-data rights, exact evaluator, and inference reproducibility. |
| Animation notebook | Educational notebook | Structure and source reviewed; runtime not executed. | Clean-kernel execution with supported Jupyter/Matplotlib environment; confirm optional display/animation backend. |

## 3. Dataset and model boundaries

- No official Make Data Count competition corpus, evaluator result, or submission ID is evidenced by this notebook-format audit.
- No official melting-point training/test data, validated scaffold split, held-out metric, model checkpoint hash, or submission ID is evidenced here.
- The Ariel notebook is a synthetic demo. It must remain clearly separated from real mission data.
- Legacy notebooks are not promoted to active status merely because they parse.
- A model is not certified by a notebook filename, a code cell that imports an estimator, or a generated prediction file. Require data manifests, leakage checks, model/checkpoint hashes, held-out metrics, and exact reproduction commands.

## 4. CI evidence

Notebook Integrity run [52360441118](https://github.com/Creatur3245/.isort.cfg/actions/runs/52360441118) passed on the reviewed exact head `258503141f06cab754c82f2fe9f4b0a42b8419ec`. Earlier run [52354377258](https://github.com/Creatur3245/.isort.cfg/actions/runs/52354377258) passed after the synthetic Ariel repair and AST-validation correction.

These runs establish the checks implemented by that workflow only. They do not establish full notebook execution, official dataset validation, external-data licensing, model reproduction, or competition acceptance.

## 5. Follow-up work

1. Keep the two legacy notebooks explicitly archived and exclude them from active submission paths.
2. Inspect the single blank legacy Markdown cell and remove it only if the archive's preservation policy permits.
3. Review the 14 long source lines in the two hardened notebooks for clarity; retain URLs, schemas, and expressions that should remain unwrapped.
4. Review the five magic-bearing legacy code cells with the appropriate notebook kernel; do not pass them through Python AST as if they were plain Python.
5. Obtain official Make Data Count and melting-point data, rules, and evaluator before any score claim.
6. Execute hardened notebooks from clean kernels with pinned dependencies and hash-verified inputs; capture logs, runtime, memory, outputs, and commit SHA.
7. Validate output schemas and metrics independently; preserve fold-level results and failed cases.
8. Reconcile the two extensionless Jupyter JSON artifacts previously found on the default branch with this PR branch. Do not assume they are represented by the six-file PR inventory until their exact path and content hashes are compared.

## 6. Final status

**NOTEBOOK STRUCTURE: PASS for six inspected files.**
**NOTEBOOK EXECUTION: NOT VERIFIED.**
**OFFICIAL DATA / MODEL REPRODUCTION: NOT VERIFIED.**
**COMPETITION ACCEPTANCE: NOT CERTIFIED.**

No notebook source was changed by this audit. The one blank legacy cell and long lines are documented for review rather than silently rewritten.


## 7. PR file-status reconciliation — 2026-12-29

A full GitHub PR file-metadata query (not a Contents API lookup on the head branch) resolves the three paths previously called out as ambiguous:

- `Untitled4.ipynb`: **removed**, 23,274 deleted lines.
- `Make Data Count 2025`: **removed**, 18,237 deleted lines.
- `ariel-data-challenge-2025`: **removed**, 1,864 deleted lines.

These are legacy paths removed by PR #2, not active files missing from the PR head. The PR adds the hardened Make Data Count notebook and a clearly labeled synthetic-only Ariel notebook. The PR's changed-file inventory also includes legacy archive notebooks and a modified animation notebook; therefore, the earlier six-file audit is a scoped snapshot, not a complete description of all notebook changes in PR #2.

Exact PR head `42a1e92e5a68aa4c825347d48d23849ce054c74a` has Notebook Integrity run [52553000687](https://github.com/Creatur3245/.isort.cfg/actions/runs/52553000687) SUCCESS, but combined commit status independently reports `pre-commit.ci - pr: failure`. Overall PR checks are not green. Notebook execution and dataset/model acceptance remain NOT VERIFIED.


## 8. Latest exact-head CI refresh — 2026-12-29

PR #2 current head is `8d46cd6de655292607a841b381810b6d9092d812`, OPEN / DRAFT / UNMERGED.

Notebook Integrity run [52563777118](https://github.com/Creatur3245/.isort.cfg/actions/runs/52563777118) completed SUCCESS on that exact head. The `validate` job ran on an assigned runner; checkout, Python setup, validator installation, notebook validation and helper-script lint all passed.

The combined commit status independently reports `pre-commit.ci - pr: failure` (provider result https://results.pre-commit.ci/run/github/976790814/1798561660.eJVXdmAhRpm3IcPWE5Hygw). Thus the Notebook Integrity workflow is green, but the overall PR check set is not green. This is static validation only; no clean-kernel notebook execution, official dataset validation, model reproduction or competition acceptance is established.

**Disposition: NOTEBOOK STATIC VALIDATION PASS; OVERALL CI NOT GREEN; EXECUTION AND OFFICIAL ACCEPTANCE NOT VERIFIED.**


## 9. Notebook and Bash integrity remediation — 2026-12-29

PR #2 exact head: \`577b5b9aef5747916d7b7d26d52919ca37043dd8\` (OPEN / DRAFT / UNMERGED).

Changes on this head:
- Hardened \`scripts/validate_notebooks.py\` to validate nbformat 4.4+, cleared outputs/execution counts, active-notebook Python AST syntax, legacy API patterns, hardcoded-secret patterns, and active-notebook IPython/shell magic.
- Added explicit checks that the Make Data Count and Melting Point hardened notebooks default \`ALLOW_SUBMISSION\` to \`0\`, disclose non-certification, and disclose that synthetic fallback is disabled.
- Added \`scripts/run_notebook_integrity.sh\` to run notebook validation, Ruff, Python compilation, Bash syntax checks for all repository \`.sh\` files, and \`git diff --check\`.
- Updated Notebook Integrity CI to invoke that single fail-fast Bash runner.

The first run of the expanded validator correctly exposed a scope mistake: legacy archived notebooks contain historical IPython magic. The validator was corrected to apply the no-magic rule only to active notebooks; archived notebooks remain separately guarded and are not treated as runnable submissions.

Exact-head Notebook Integrity run [52596067330](https://github.com/Creatur3245/.isort.cfg/actions/runs/52596067330) completed SUCCESS on \`577b5b9aef5747916d7b7d26d52919ca37043dd8\`. The job log records:
- six notebook files validated;
- schema, cleared outputs, contest guards, and active-cell syntax checks passed;
- Ruff passed;
- Python helper compilation passed;
- Bash syntax passed for the repository shell runner;
- \`git diff --check\` passed.

The combined status still reports \`pre-commit.ci - pr: failure\`. The pre-commit provider diagnostics were not accessible; this check is unresolved and the overall PR check set is not green.

**Limit:** this is static notebook integrity and shell-syntax evidence only. No clean-kernel execution of the Make Data Count or Melting Point research pipelines, no official dataset run, no model-score reproduction, and no contest submission/acceptance is established.

**Disposition: NOTEBOOK STATIC VALIDATION PASS; BASH SYNTAX PASS; PRE-COMMIT CHECK UNRESOLVED/FAIL; CLEAN-KERNEL EXECUTION AND OFFICIAL CONTEST ACCEPTANCE NOT VERIFIED.**


## 10. Contest-rule cross-check and local pre-commit reproduction — 2026-12-29

PR #2 exact head at this check: \`7a58f49cd601fa364f9c68ceca70afc3acbedc47\` (OPEN / DRAFT / UNMERGED).

Notebook changes included by this head:
- Make Data Count hardened notebook: added a synthetic-only evaluator contract fixture for dense-article F1, explicit \`Missing\` negative tuples, ignored unlabeled candidates in sparse articles, duplicate prediction rejection, and prohibition on submitting \`Missing\`. The evaluator logic is aligned to the Kaggle staff clarification at https://www.kaggle.com/competitions/make-data-count-finding-data-references/discussion/589314. The fixture is source-added but has NOT been executed against the official corpus.
- Melting Point hardened notebook: explicitly records \`Tm\` in Kelvin (K) without conversion and records the official Kaggle data-page MIT metadata reference. The notebook continues to require real train/test/sample files, scaffold-grouped validation, and opt-in submission.
- Both notebooks retain the not-certified/not-submitted status and default \`ALLOW_SUBMISSION=0\`.

Exact-head Notebook Integrity run [52596744031](https://github.com/Creatur3245/.isort.cfg/actions/runs/52596744031) completed SUCCESS on \`7a58f49cd601fa364f9c68ceca70afc3acbedc47\`. The run executed the repository pre-commit suite: YAML, JSON, Python AST, merge-conflict, case-conflict, private-key, end-of-file, trailing-whitespace, Ruff, and Ruff format hooks all passed. The separate notebook validator checked six notebook files; Ruff check/format, Python compilation, Bash syntax, and \`git diff --check\` also passed.

The earlier pre-commit failure was traced to Ruff linting two intentionally archived legacy notebooks (\`make_data_count_2025_legacy.ipynb\`, \`melting_point_exploration_legacy.ipynb\`) as if they were active code. Those notebooks retain their archival Run-All guard and remain covered by JSON, whitespace, and other applicable checks; only the Ruff lint hook now excludes those two archived paths. The complete local \`pre-commit run --all-files\` then passed on this exact head.

The separate hosted \`pre-commit.ci - pr\` status still reports FAILURE at this check, despite the reproducible local pre-commit suite passing. Treat that external status as unresolved/stale until its provider reports a fresh success; overall PR checks are not green.

**Execution boundary:** no clean-kernel execution of the Make Data Count or Melting Point model notebooks, no official Kaggle corpus, no model-score reproduction, and no contest submission/acceptance is established. The Make Data Count synthetic metric fixture is not yet runtime-executed.

**Disposition: NOTEBOOK STATIC VALIDATION PASS; LOCAL PRE-COMMIT PASS; BASH SYNTAX PASS; EXTERNAL PRE-COMMIT STATUS UNRESOLVED; OFFICIAL DATA/MODEL EXECUTION NOT VERIFIED.**


## 11. Latest documentation-head verification — 2026-12-29

PR #2 exact head: \`16612c40f4692601d32f3fa8ab0dbfb2251f4506\` (OPEN / DRAFT / UNMERGED).

Notebook Integrity run [52596896742](https://github.com/Creatur3245/.isort.cfg/actions/runs/52596896742) completed SUCCESS on this exact head. The complete local pre-commit suite passed (YAML, JSON, AST, merge/case conflicts, private-key scan, EOF, whitespace, Ruff, Ruff format); the six-notebook validator, Python compilation, Bash syntax, and \`git diff --check\` passed.

The combined status for this exact head reports \`pre-commit.ci - pr: success\`. This supersedes the earlier external-provider failure noted in section 10.

**Final disposition for this head: NOTEBOOK STATIC VALIDATION PASS; PRE-COMMIT PASS; BASH SYNTAX PASS.** The competition model notebooks still have NOT_RUN status pending real authorized inputs and a clean-kernel data run; no official score or acceptance is claimed.
