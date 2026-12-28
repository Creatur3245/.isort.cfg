# Competition notebook, dataset, and model audit

**Reviewed source snapshot:** PR #2 code commit `3c07705e17cedc2dad70e979ad8a48beabf2ba1b`
**Disposition:** two hardened research baselines and one explicitly synthetic Ariel demonstration exist. No real competition data or trained model artifact is checked into this repository.

| Notebook | Classification | Inputs / outputs | Certification status |
|---|---|---|---|
| `make_data_count_2025_hardened.ipynb` | Offline-first text extraction + TF-IDF/logistic-regression baseline | Requires actual Kaggle train/test XML/PDF, labels, and sample submission. Writes preview by default and a hash manifest. | NOT EXECUTED / NOT SUBMITTED |
| `melting_point_hardened_baseline.ipynb` | RDKit descriptor + RandomForest regression baseline | Requires real train/test/sample CSV files and approved RDKit environment. Writes preview by default and a hash manifest. | NOT EXECUTED / NOT SUBMITTED |
| `make_data_count_2025_legacy.ipynb` | Legacy historical notebook | Retained for comparison only. | ARCHIVED / NOT A SUBMISSION |
| `melting_point_exploration_legacy.ipynb` | Legacy exploratory notebook | Retained for comparison only. | ARCHIVED / NOT A SUBMISSION |
| `ariel_data_challenge_2025_synthetic_demo.ipynb` | Synthetic visualization demonstration | Simulated values only; no actual Ariel observations or validated mission model. | SYNTHETIC ONLY |
| `python/A.30-Animation-in-Jupyter-Notebooks.ipynb` | General notebook example | Not a competition dataset/model pipeline. | OUT OF COMPETITION SCOPE |


## 2026-12-28 static review and remediation

- Re-fetched six notebook files from the PR branch and parsed each as JSON. All six report nbformat 4 / minor 5; all have cleared code-cell outputs and null execution counts.
- Notebook inventory reviewed: synthetic Ariel demo (53 cells before repair), hardened Make Data Count (15), legacy Make Data Count (233), legacy melting-point exploration (166), hardened melting-point baseline (10), and Jupyter animation example (20).
- The synthetic Ariel notebook contained numerous code cells whose source had been concatenated without line breaks, making the Python source malformed. Replaced the entire notebook with a two-cell, reproducible NumPy/Pandas/Matplotlib toy visualization. Removed misleading synthetic model-performance scores and unneeded Kaggle input directory traversal. The first markdown cell explicitly says it is not Ariel mission data. The first validation run found that the new disclaimer did not contain the validator's exact required phrase `SYNTHETIC DEMO ONLY`; the markdown heading was corrected to match the existing safety gate.
- Added the synthetic notebook to the validator's active Python AST-check set. The existing CI validator will now parse its code cell with `ast.parse` when the Notebook Integrity workflow runs.
- `Untitled4.ipynb` appears in the changed-filename list but could not be fetched from the PR branch (GitHub Contents API returned 404; per-file patch was null). Its disposition is unresolved and it is not counted among the six successfully re-fetched notebooks.
- JSON parsing and source/metadata checks were performed by re-fetching repository files. The Notebook Integrity workflow and Python AST execution check have not yet completed on the updated exact head. No notebook was executed and no competition data, scientific observations, model score, or trained model was certified.

## Dataset and model inventory

- No competition input datasets are committed in this repository tree.
- No fitted model/checkpoint files are committed.
- Both hardened baselines reject missing real inputs instead of fabricating substitutes.
- Make Data Count records source-file hashes, grouped validation metrics, and submission-preview hashes. Validate current official label semantics and candidate coverage on official data before submission.
- Melting Point uses scaffold-grouped cross-validation and refuses invalid SMILES, ID overlap, non-finite targets, and schema mismatch. Its OOF MAE is not established until real competition files and an approved RDKit runtime are available.
- The Ariel notebook is synthetic by design; simulated plots and metrics must never be described as mission observations or a validated scientific model.

## Required gates

1. Verify official dataset version, terms/license, exact input hashes, row counts, and schema.
2. Record Python/library versions, exact notebook/repository SHA, seeds, and preprocessing/model settings.
3. Execute in the intended offline Kaggle-compatible environment and retain logs and outputs.
4. Validate against the current official evaluator and sample-submission schema.
5. Independently inspect leakage, coverage, duplicates, target units, and output constraints.
6. Keep `ALLOW_SUBMISSION=0` until a human reviews the run manifest and submission preview.

This inventory does not certify a score, trained model, or submission.
