# Competition and research notebook portfolio

This repository contains research notebooks and historical experiments. A notebook is not certified merely because it parses or contains a model score.

## Canonical, guarded notebooks

| Notebook | Purpose | Current status |
|---|---|---|
| `make_data_count_2025_hardened.ipynb` | Offline Make Data Count baseline using real Kaggle inputs, updated `Missing` semantics, grouped validation, and preview-only submission gate | Not run on competition data; not certified |
| `melting_point_hardened_baseline.ipynb` | RDKit descriptors with scaffold-grouped out-of-fold MAE | Not run on competition data; not certified |
| `ariel_data_challenge_2025_synthetic_demo.ipynb` | Visualization practice using simulated star/signal data only | Synthetic demo; not a real Ariel dataset analysis |
| `python/A.30-Animation-in-Jupyter-Notebooks.ipynb` | Generic local image-sequence animation | Requires authorized local imagery |

## Archived notebooks

- `make_data_count_2025_legacy.ipynb` — historical scratchpad; Run-All guard enabled. It contained dummy labels/data, external downloads, and invalid evaluation.
- `melting_point_exploration_legacy.ipynb` — historical scratchpad; Run-All guard enabled. It contained synthetic fallback, in-sample MAE, and inconsistent split/submission attempts.

Do not use archived notebooks for submissions or performance claims.

## Reproducibility and execution

- Competition notebooks require the actual competition input directories; missing data raises an error. No fabricated fallback rows or labels are created.
- The Make Data Count notebook does not download external articles and includes the updated staff clarification for `Missing` labels. Cross-check the evaluator against the official competition evaluator before any submission.
- The melting-point baseline groups by RDKit Murcko scaffold to reduce structural leakage.
- Both competition notebooks default to preview-only. Set `ALLOW_SUBMISSION=1` only after manual review of rules, data, schema, and output.
- Notebooks record source hashes and run settings; outputs are cleared in Git to avoid stale evidence.
- Use `python scripts/validate_notebooks.py` and the Notebook Integrity workflow before accepting changes.

## Repository standards

- `.isort.cfg` contains import sorting configuration.
- `.pre-commit-config.yaml` provides YAML/JSON/Python and secret checks.
- Notebook integrity CI validates nbformat, cleared outputs, archive guards, and secret/API patterns.

## Licensing

No repository-level license was present in the reviewed default branch. See `LICENSE_STATUS.md`. Third-party datasets, model weights, code, and competition materials retain their own terms.
