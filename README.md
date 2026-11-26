# AWARD: Agentic Workflow Artifacts and Runs Dataset
## Replication Package

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![uv](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json)](https://github.com/astral-sh/uv)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.18439201-blue)](https://doi.org/10.5281/zenodo.18439201)
[![Hugging Face](https://img.shields.io/badge/%F0%9F%A4%97%20Hugging%20Face-award--dataset-yellow)](https://huggingface.co/datasets/award-dataset/award)

> **Note**: For Spanish documentation, please see [README.es.md](README.es.md).  
> In the institutional context of Universidad de La Frontera (UFRO), this dataset is designated as **CEFA** (*Conjunto Estructurado de Flujos Agénticos*).

---

## 📌 Overview

This repository hosts the **Open Science Replication Package** for the empirical study on **GitHub Agentic Workflows (GH-AW)**. It provides independent scripts, ground-truth control manifests, and interactive Jupyter notebooks allowing researchers to verify and reproduce all quantitative tables and figures reported in the study:

- **Dataset Architecture & Volumetrics**: Volumetric and dimensional overview across 7 relational tables (288 repositories, 216,657 records, 710.95 MB).
- **Ground Truth Benchmark**: Characterization of the 6 independent control repositories (3,593 commits, 109 versions, 105 locks).
- **Data Quality Dimensions**: Empirical verification of Correctness, Completeness, and Traceability at 100.0%.
- **Empirical Visual Analytics**: Monthly temporal evolution, run outcomes (50.2% success, 26.7% skipped, 19.0% failure), lock synchronization (72.9%), and syntax validity (54.1%).

---

## 📂 Repository Structure

```text
award/
├── data/
│   └── reference_manifests/      # Ground-truth manifests for 6 control repositories
│       ├── applewirelesskeyboard.json
│       ├── beam.json
│       ├── FsAutoComplete.json
│       ├── grunt-patch-wordpress.json
│       ├── pulumi-datadog.json
│       └── TermBeam.json
├── docs/                         # Academic landing page (GitHub Pages)
├── notebooks/
│   └── reproduce_results.ipynb   # Main reproduction notebook (DuckDB + Parquet)
├── scripts/
│   └── verify_environment.py    # Environment check script
├── environment.yml               # Conda environment definition
├── pyproject.toml                # uv / PEP 621 project configuration
├── requirements.txt              # Standard pip dependencies
├── LICENSE                       # CC-BY-4.0 International Public License
├── README.md                     # English documentation (Primary)
└── README.es.md                  # Spanish documentation (Secondary)
```

---

## ⚡ Quickstart

We recommend using [**uv**](https://docs.astral.sh/uv/) for ultra-fast, reproducible dependency management.

### Option A: Using `uv` (Recommended)

1. **Clone the repository:**
   ```bash
   git clone https://github.com/e-arevalo/award.git
   cd award
   ```

2. **Sync dependencies and create environment:**
   ```bash
   uv sync
   ```

3. **Verify the environment:**
   ```bash
   uv run python scripts/verify_environment.py
   ```

4. **Launch the interactive replication notebook:**
   ```bash
   uv run jupyter lab notebooks/reproduce_results.ipynb
   ```

   *Or execute headless to generate all outputs and figures:*
   ```bash
   uv run jupyter nbconvert --to notebook --execute notebooks/reproduce_results.ipynb
   ```

### Option B: Using Standard Python `venv` & `pip`

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
python scripts/verify_environment.py
jupyter lab notebooks/reproduce_results.ipynb
```

---

## 📊 Dataset Access

The dataset tables are hosted in Apache Parquet format on Hugging Face:
- **Repository**: [`award-dataset/award`](https://huggingface.co/datasets/award-dataset/award)
- **Format**: Apache Parquet (Snappy compression)
- **Local Fallback**: If parquet files are placed in `../gaw_dataset/data/output/full/` or `./data/tables/`, the notebook detects them automatically.

---

## 📜 License

This replication package and the accompanying AWARD dataset are licensed under the **Creative Commons Attribution 4.0 International License (CC-BY-4.0)**. See [LICENSE](LICENSE) for full details.

---

## 📖 Citation

If you use the AWARD dataset or this replication package in your research, please cite:

```bibtex
@dataset{arevalo2026award,
  author    = {Arévalo, Eduardo and Valenzuela, Pablo},
  title     = {AWARD: Agentic Workflow Artifacts and Runs Dataset},
  year      = {2026},
  publisher = {Zenodo / Hugging Face},
  doi       = {10.5281/zenodo.18439201},
  url       = {https://github.com/e-arevalo/award}
}
```
