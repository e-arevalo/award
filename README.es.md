# AWARD: Agentic Workflow Artifacts and Runs Dataset
## Paquete de Replicabilidad

[![Licencia: CC BY 4.0](https://img.shields.io/badge/Licencia-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![uv](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json)](https://github.com/astral-sh/uv)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.18439201-blue)](https://doi.org/10.5281/zenodo.18439201)
[![Hugging Face](https://img.shields.io/badge/%F0%9F%A4%97%20Hugging%20Face-award--dataset-yellow)](https://huggingface.co/datasets/award-dataset/award)

> **Nota**: Para la documentación principal en inglés, consulte [README.md](README.md).  
> En el marco del proyecto de titulación en la Universidad de La Frontera (UFRO), este conjunto de datos se denomina institucionalmente **CEFA** (*Conjunto Estructurado de Flujos Agénticos*).

---

## 📌 Resumen

Este repositorio contiene el **Paquete de Replicabilidad de Ciencia Abierta** para el estudio empírico sobre **GitHub Agentic Workflows (GH-AW)**. Proporciona los manifiestos de control independientes, scripts de validación y cuadernos interactivos Jupyter para contrastar y reproducir los resultados cuantitativos y figuras reportadas en el manuscrito de tesis:

- **Arquitectura y Volumetría del Dataset**: Resumen volumétrico y dimensional de las 7 tablas Parquet (288 repositorios consolidados, 216.657 registros, 710,95 MB).
- **Patrón de Control (Ground Truth)**: Caracterización del conjunto de referencia independiente (6 repositorios de control, 3.593 commits, 109 versiones, 105 locks).
- **Métricas de Calidad de Extracción**: Métricas cuantitativas de Correctitud, Completitud y Trazabilidad al 100,0%.
- **Distribuciones Empíricas y Analítica Visual**: Evolución temporal mensual, resultados de ejecución (50,2% éxito, 26,7% omitido, 19,0% fallo), sincronización de locks (72,9%) y validez sintáctica (54,1%).

---

## 📂 Estructura del Repositorio

```text
award/
├── data/
│   └── reference_manifests/      # Manifiestos de control para los 6 repositorios de referencia
│       ├── applewirelesskeyboard.json
│       ├── beam.json
│       ├── FsAutoComplete.json
│       ├── grunt-patch-wordpress.json
│       ├── pulumi-datadog.json
│       └── TermBeam.json
├── docs/                         # Página de difusión académica (GitHub Pages)
├── notebooks/
│   └── reproduce_results.ipynb   # Cuaderno de replicabilidad (DuckDB + Parquet)
├── scripts/
│   └── verify_environment.py    # Verificación del entorno
├── environment.yml               # Definición para Conda
├── pyproject.toml                # Configuración uv / PEP 621
├── requirements.txt              # Dependencias pip estándar
├── LICENSE                       # Licencia CC-BY-4.0 Internacional
├── README.md                     # Documentación principal en inglés
└── README.es.md                  # Documentación complementaria en español
```

---

## ⚡ Inicio Rápido

Recomendamos utilizar [**uv**](https://docs.astral.sh/uv/) por su velocidad y reproducibilidad estricta.

### Opción A: Utilizando `uv` (Recomendado)

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/e-arevalo/award.git
   cd award
   ```

2. **Sincronizar dependencias e inicializar el entorno:**
   ```bash
   uv sync
   ```

3. **Verificar el entorno:**
   ```bash
   uv run python scripts/verify_environment.py
   ```

4. **Ejecutar el cuaderno interactivo de replicación:**
   ```bash
   uv run jupyter lab notebooks/reproduce_results.ipynb
   ```

   *O ejecutar en modo no interactivo para regenerar salidas y figuras:*
   ```bash
   uv run jupyter nbconvert --to notebook --execute notebooks/reproduce_results.ipynb
   ```

### Opción B: Utilizando Python estándar `venv` y `pip`

```bash
python -m venv .venv
source .venv/bin/activate  # En Windows: .venv\Scripts\activate
pip install -r requirements.txt
python scripts/verify_environment.py
jupyter lab notebooks/reproduce_results.ipynb
```

---

## 📊 Acceso a los Datos

Las tablas del conjunto de datos se encuentran alojadas en Apache Parquet en Hugging Face:
- **Repositorio**: [`award-dataset/award`](https://huggingface.co/datasets/award-dataset/award)
- **Formato**: Apache Parquet (compresión Snappy)
- **Modo Local**: Si los archivos Parquet se ubican en `../gaw_dataset/data/output/full/` o `./data/tables/`, el cuaderno los detecta automáticamente.

---

## 📜 Licencia

Este paquete de replicabilidad y el conjunto de datos AWARD se distribuyen bajo la licencia **Creative Commons Atribución 4.0 Internacional (CC-BY-4.0)**. Véase [LICENSE](LICENSE).

---

## 📖 Citación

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
