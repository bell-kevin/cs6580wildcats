"""Centralized project configuration."""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = PROJECT_ROOT / "data" / "raw"
INTERIM_DIR = PROJECT_ROOT / "data" / "interim"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
RESULTS_DIR = PROJECT_ROOT / "results"

USGS_RAW_FILE = RAW_DIR / "great_salt_lake_levels.tsv"
OPEN_METEO_RAW_FILE = RAW_DIR / "ogden_weather_daily.json"
JOINED_DATA_FILE = PROCESSED_DIR / "northern_utah_environment_daily.csv"
MODEL_METRICS_FILE = RESULTS_DIR / "model_metrics.json"
FEATURE_IMPORTANCE_FIG = RESULTS_DIR / "feature_importance.png"
CORRELATION_FIG = RESULTS_DIR / "correlation_heatmap.png"
TARGET_DIST_FIG = RESULTS_DIR / "target_distribution.png"

START_DATE = "2021-01-01"
END_DATE = "2024-12-31"
USGS_SITE = "10010000"
OGDEN_LATITUDE = 41.223
OGDEN_LONGITUDE = -111.9738
