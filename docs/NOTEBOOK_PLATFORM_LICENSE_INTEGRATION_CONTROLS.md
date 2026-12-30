# Notebook platform, licensing, and integration controls

Audit date: 2026-12-27

## Scope and status

This repository contains a Kaggle/Colab-style melting-point regression notebook. Its competition identity, dataset publisher, dataset version, official competition rules URL, and the original source/license of the notebook have not yet been established from repository evidence. Do not infer these from the local filename or from the notebook's task text.

There is no root `LICENSE`, `LICENCE`, or `COPYING` file in this repository branch. No license is granted by the absence of a license file. Before public redistribution, confirm authorship and rights for the notebook, copied code, plots, and every attached or downloaded dataset. Confirm the competition's code-sharing and submission terms separately from the dataset's own license.

## Input and runtime contract

The maintained notebook now has an initial fail-closed preflight:
- It requires real `train.csv`, `test.csv`, and `sample_submission.csv` files.
- It accepts explicit `MELTING_POINT_TRAIN_CSV`, `MELTING_POINT_TEST_CSV`, and `MELTING_POINT_SAMPLE_SUBMISSION_CSV` environment variables.
- It checks preferred Kaggle paths, then searches attached Kaggle inputs and the Colab `/content` directory.
- Ambiguous dataset matches fail and require explicit paths.
- Empty files fail.
- Missing competition inputs fail; synthetic data must not be used to produce a competition submission.

Platform expectations:
- **Kaggle:** attach the exact permitted dataset to the notebook version; verify the competition/data terms; inputs are read-only under `/kaggle/input`; artifacts go to `/kaggle/working`.
- **Colab:** mount or upload the exact permitted files, or set the three environment variables. Do not assume a Drive mount exists.
- **Local Jupyter:** install dependencies in a dedicated environment and set the three paths. Do not assume Kaggle paths or credentials exist.
- **GitHub Actions:** perform static notebook validation only unless a controlled, licensed, non-sensitive fixture dataset is explicitly supplied. CI must not fetch competition data or use personal platform credentials.

The notebook selects `/kaggle/working` when available and otherwise writes to a local `outputs/` directory. Model and submission outputs are not source-controlled evidence.

## Submission safety

The notebook now disables synthetic-data fallback and adds pre-write checks that:
1. Require exact sample-submission column names and order.
2. Require the same row count.
3. Require IDs and their order to match the sample submission when an `id` column exists.
4. Require every `Tm` prediction to be finite and numeric.

These checks protect file shape and basic data integrity; they do not prove competition eligibility, model quality, or that the attached data is the authorized dataset. Do not upload a file until the competition identity, data version, rules, and generated artifact have been independently checked.

## Validation and modeling limitations

The grouped holdout split now uses `GroupShuffleSplit` rather than treating group labels as classes in `StratifiedShuffleSplit`. This avoids deliberately splitting individual group members across the holdout boundary in that split. It does not certify every other cross-validation path in the notebook.

Several repeated model-training and Optuna cells remain. Some printed baseline/tuned metrics are explicitly training-set metrics, not unbiased validation scores. Do not compare or publish those as validation results. A complete scientific review must still:
- consolidate duplicate training/tuning paths without discarding experiment provenance;
- fit preprocessing/feature selection only inside each training fold using sklearn Pipelines where applicable;
- verify that group-aware cross-validation is used when the dataset contains meaningful groups;
- record fixed seeds, fold definitions, scoring metric, trial budget, and study storage;
- compare candidates on an untouched holdout or competition-defined validation protocol;
- record package versions, hardware/runtime, data hashes, and output hashes;
- confirm that feature engineering uses only permitted input columns and does not incorporate target/test-label leakage.

The notebook contains historical saved outputs. They are not proof that the current source runs successfully. The current CI validates notebook JSON and compiles ordinary Python code cells after removing notebook shell/magic lines; it does not execute model training or contact Kaggle/Colab.

## Dependencies and integrations

Repeated inline `!pip install` cells remain a reproducibility weakness. The project must next establish and test a versioned dependency lock compatible with the intended Python versions and platforms. Do not claim offline operation while required packages are absent from the runtime. RDKit, XGBoost, SHAP, Optuna, scikit-learn, pandas, and plotting dependencies need explicit compatibility evidence before a full run.

No Kaggle API token, Google Drive credential, Colab secret, or external model endpoint is required by the preflight. Any future API integration must be optional, least-privilege, timeout-bounded, and secret-manager-backed. CI must use mocked or synthetic *test fixtures only* and must not submit to competitions or access private user accounts.

## Next certification gates

- Identify the exact competition and dataset source/version and archive the applicable rules/terms.
- Establish code and data licenses independently; add a root license only after rights are confirmed.
- Consolidate duplicated cells and move dependencies to a reviewed lock file.
- Run notebook JSON validation and Python-cell syntax CI on the current head.
- Execute clean-kernel Kaggle Save & Run All and a separately configured Colab run with the same hashed data inputs.
- Verify sample submission output and record artifact hashes; do not submit automatically.
- Record all failures, unavailable checks, and platform-specific limitations. A partial matrix is not certification.


## Separate animation notebook

`python/A.30-Animation-in-Jupyter-Notebooks.ipynb` is a separate Matplotlib/Pillow/FFmpeg example. It expects annual PNG files named by four-digit year in `TIMELAPSE_IMAGE_DIR`; it now validates the directory, frame count, filename years, uniqueness, ordering, and common image dimensions. MP4 export fails clearly when FFmpeg is unavailable and writes to `NOTEBOOK_OUTPUT_DIR`.

The images themselves are not included in the repository. Their provenance, location/date accuracy, copyright, and reuse permissions remain unverified. The cited Matplotlib/animation blog examples are reference material, not proof that the source imagery is licensed. The reactor simulation example is a distinct synthetic mathematical demonstration and must not be confused with archaeological or satellite evidence.
