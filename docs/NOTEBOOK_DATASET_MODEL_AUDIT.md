# Competition notebook, dataset, and model audit

**Audited source:** PR #2 head `6d0b5d8a14698520a82f38bf81835ffb4a3cac8c`  
**Disposition:** two hardened research baselines and one explicitly synthetic Ariel demonstration exist. No real competition data or trained model artifact is checked into this repository.

| Notebook | Classification | Inputs / outputs | Certification status |
|---|---|---|---|
| `make_data_count_2025_hardened.ipynb` | Offline-first text extraction + TF-IDF/logistic-regression baseline | Requires actual Kaggle train/test XML/PDF, labels, and sample submission. Writes preview by default and a hash manifest. | NOT EXECUTED / NOT SUBMITTED |
| `melting_point_hardened_baseline.ipynb` | RDKit descriptor + RandomForest regression baseline | Requires real train/test/sample CSV files and approved RDKit environment. Writes preview by default and a hash manifest. | NOT EXECUTED / NOT SUBMITTED |
| `make_data_count_2025_legacy.ipynb` | Legacy historical notebook | Retained for comparison only. | ARCHIVED / NOT A SUBMISSION |
| `melting_point_exploration_legacy.ipynb` | Legacy exploratory notebook | Retained for comparison only. | ARCHIVED / NOT A SUBMISSION |
| `ariel_data_challenge_2025_synthetic_demo.ipynb` | Synthetic visualization demonstration | Simulated values only; no actual Ariel observations or validated mission model. | SYNTHETIC ONLY |
| `python/A.30-Animation-in-Jupyter-Notebooks.ipynb` | General notebook example | Not a competition dataset/model pipeline. | OUT OF COMPETITION SCOPE |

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
