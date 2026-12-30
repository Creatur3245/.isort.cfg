# Shared isort configuration and notebook research artifacts

This repository contains a shared isort configuration and two legacy Jupyter notebooks. The notebooks are research artifacts, not currently certified competition submissions or reproducible pipelines.

## Import sorting configuration

The canonical configuration is `.isort.cfg` at the repository root. It uses the Black profile, an 88-character line length, and explicit import sections. Projects can reuse it with:

```bash
isort --settings-path .isort.cfg path/to/python
```

## Notebook inventory

### `Untitled4.ipynb`

A large melting-point regression experiment. It references external competition files at:

- `/kaggle/input/melting-point/train.csv`
- `/kaggle/input/melting-point/test.csv`
- `/kaggle/input/melting-point/sample_submission.csv`

Those data files are not tracked in this repository. Do not treat the saved notebook outputs or synthetic fallback data as official competition results. The saved notebook contains historical errors, an interrupted optimization run, repeated data-loading/training sections, and Jupyter-specific `run_cell_id` calls. A clean run and data-backed score reproduction are outstanding.

### `python/A.30-Animation-in-Jupyter-Notebooks.ipynb`

The first animation example expects a local `timelapse_images/` directory containing sequential PNG frames (for example, `2017.png`, `2018.png`). That folder is not present in the tracked repository. MP4 export also requires an FFmpeg executable available to Matplotlib.

See `python/README.md` for the asset and runtime contract.

## Dependencies

`requirements-notebooks.txt` lists direct Python dependencies used by the notebooks. It is a compatibility-oriented input manifest, not a resolved lock file. Pin and test exact versions in the target Kaggle/Colab/Jupyter runtime before certifying a run.

## Validation status

- Notebook JSON structure: inspected.
- Clean notebook execution: not verified.
- External datasets and animation frames: not included / not verified.
- Model scores and output files: not independently reproduced.
