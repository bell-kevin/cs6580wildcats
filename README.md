<a name="readme-top"></a>

# Northern Utah Wind & Great Salt Lake Intelligence

## Team
- Team name: Wildcats Analytics
- Roles: Data Engineer, Modeling Lead, Analytics Engineer, Git/Project Manager

## High-Level Overview
This repository contains a full end-to-end data science capstone project focused on **Northern Utah**. The system ingests two open datasets, joins them by date, engineers features, trains a predictive model, generates EDA visuals, and loads outputs into PostgreSQL.

### Business question
Can Great Salt Lake elevation trends plus Ogden weather conditions explain and predict high-wind days that may increase blowing-dust risk readiness needs?

## Datasets (2 required, both open/free/no key)
1. **USGS NWIS Daily Values** (Great Salt Lake station `10010000`, parameter `62614` elevation).
2. **Open-Meteo Archive API** (Ogden daily weather: temperature, precipitation, humidity, max wind speed).

Both are script-downloadable and small enough for GitHub-friendly workflows because raw data files are not committed.

## Repository Structure (TDSP-aligned)
- `data/raw` - raw downloaded files (gitignored)
- `data/interim` - optional intermediate data (gitignored)
- `data/processed` - model-ready data output (gitignored)
- `docs/` - charter and data dictionary
- `notebooks/` - verification-of-life notebook
- `src/` - production scripts
- `results/` - generated plots and metrics (gitignored)
- `tests/` - automated tests

## Quickstart
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Install PostgreSQL (Ubuntu/Debian)
```bash
sudo apt-get update
sudo apt-get install -y postgresql postgresql-client
```

### Start local PostgreSQL and create DB
```bash
scripts/start_postgres_local.sh
```

### Run full project pipeline
```bash
scripts/run_pipeline.sh
```

### Run tests
```bash
pytest -q
```

## Outputs
- Processed dataset: `data/processed/northern_utah_environment_daily.csv`
- Model metrics: `results/model_metrics.json`
- Visuals:
  - `results/target_distribution.svg`
  - `results/correlation_heatmap.svg`
  - `results/feature_importance.svg`
- PostgreSQL tables:
  - `analytics.environment_daily`
  - `analytics.model_metrics`

<p align="right"><a href="#readme-top">back to top</a></p>
