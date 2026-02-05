# Technical Baseline Report

## Pipeline status
- Ingestion script implemented (`src/data_ingestion.py`).
- Cleaning/join script implemented (`src/data_cleaning.py`).
- Modeling and EDA generation script implemented (`src/modeling.py`).
- PostgreSQL load script implemented (`src/database.py`).

## Reproducibility
A single command (`scripts/run_pipeline.sh`) executes ingestion through database load.

## Join strategy
Join key is **date** at daily granularity between:
- USGS daily lake elevation
- Open-Meteo daily weather

## Known constraints
- This baseline uses weather-based wind target as a proxy for dust-risk readiness.
- Future sprint extension can incorporate direct PM2.5/PM10 station measurements.
